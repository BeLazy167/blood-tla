"""What the five checks share: run a checker, read its answer, compare it with TLC's, and test a trace."""
import argparse
import hashlib
import json
import os
import re
import resource
import shlex
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH = Path(os.environ.get("TLABENCH", HERE.parent.parent / "tlabench")).resolve()      # a checkout with TLC and the models installed
REFUSAL = re.compile(r"unsupported|not supported", re.I)
REFUSAL_STATUSES = (75, 150, 151)
COUNTS = ("generated", "distinct", "queue", "depth")


def tlc_command(heap_mb=2000):
    t = BENCH / ".tools/tlc"
    return [f"{t}/jdk/bin/java", f"-Xmx{heap_mb}m", "-XX:+UseSerialGC", "-XX:TieredStopAtLevel=1", "-cp",
            f"{t}/tla2tools.jar:{t}/CommunityModules-deps.jar:{t}/tlapm-library", "tlc2.TLC",
            "-noGenerateSpecTE", "-seed", "1", "-fp", "0", "-lncheck", "final", "-metadir", "{dir}/tlc-states"]


# ---------------------------------------------------------------- answers

@dataclass
class Answer:
    exit: int | None                # None: stopped at the time limit
    verdict: str                    # ok, invariant, deadlock, property, error, none
    names: list = field(default_factory=list)      # the violated invariants or properties; "line 8, ..." when TLC has no name
    generated: int | None = None
    distinct: int | None = None
    queue: int | None = None
    depth: int | None = None
    states: list = field(default_factory=list)     # one {variable: value text} per printed state
    numbers: list = field(default_factory=list)    # the N of every "State N:" line
    back: int | None = None         # "Back to state N"
    stutters: bool = False
    printed: list = field(default_factory=list)    # lines written by Print and PrintT, see printed_lines
    refused: bool = False
    text: str = ""

    @property
    def loops(self):
        return bool(self.back or self.stutters)

    def line(self):
        n = lambda v: "-" if v is None else v
        loop = f" back to {self.back}" if self.back else " stuttering" if self.stutters else ""
        return (f"{self.verdict} exit={'timeout' if self.exit is None else self.exit} generated={n(self.generated)} "
                f"distinct={n(self.distinct)} queue={n(self.queue)} depth={n(self.depth)} trace={len(self.states)}{loop}")


STATE = re.compile(r"^(?:/\\ )?(\w+) = ", re.M)


def read_state(block):
    marks = list(STATE.finditer(block))
    ends = [m.start() for m in marks[1:]] + [len(block)]
    return {m[1]: block[m.end():e].strip() for m, e in zip(marks, ends)}


# Every line a checker writes itself before its first error. What is left was written by the specification.
OWN_LINE = re.compile(r"\s*$|TLC2 Version |Warning: |\(Use the -nowarning option|Running (?:breadth|depth)-first search |Parsing |"
                      r"Semantic processing of |Linting of |Starting\.\.\. |Comput(?:ing|ed) (?:\d+ )?initial states|Finished |Progress\(|"
                      r"Implied-temporal checking--|Checking (?:\d+ branches of )?temporal properties |Model checking completed\. |"
                      r"  Estimates of the probability |  because two distinct states |  calculated \(optimistic\): |"
                      r"  based on the actual fingerprints: |[\d,]+ states generated, |The depth of the complete state graph |"
                      r"The average outdegree of the complete state graph |blood-tla: ")


def printed_lines(text, verdict):
    """The lines that Print and PrintT wrote.

    TLC writes them as they are, so they are the lines that nothing else explains. An evaluation error is explained in
    prose that quotes values, so nothing after it counts. After a violation TLC evaluates the steps of the trace again,
    and a line that starts with << is the specification's.
    """
    error = re.search(r"^Error: ", text, re.M)
    before, after = (text[:error.start()], text[error.start():]) if error else (text, "")
    if started := re.search(r"^Starting\.\.\. .*\n", before, re.M):
        before = before[started.end():]
    before = re.sub(r"^(Warning: .*\n)line \d+, col \d+ to .*\n", r"\1", before, flags=re.M)     # the place of a warning
    return ([l for l in before.splitlines() if not OWN_LINE.match(l)]
            + [l for l in after.splitlines() if l.startswith("<<") and verdict != "error"])


def read_answer(text, exit):
    text = text.replace("\r\n", "\n")
    a = Answer(exit, "none", text=text)
    counts = re.findall(r"^([\d,]+) states generated, ([\d,]+) distinct states found, ([\d,]+) states left on queue", text, re.M)
    if counts:
        a.generated, a.distinct, a.queue = (int(c.replace(",", "")) for c in counts[-1])
    depth = re.findall(r"^The depth of the complete state graph search is (\d+)", text, re.M)
    a.depth = int(depth[-1]) if depth else None

    found = []
    if m := re.search(r"Invariant (\S+) is violated", text):
        found.append(("invariant", [m[1]]))
    if "Deadlock reached" in text:
        found.append(("deadlock", []))
    if m := re.search(r"(?:Action property|Property|Temporal propert(?:y|ies)) ?(.*?) ?(?:is|was|were) violated", text):
        # TLC names an unnamed action property by its position: "Action property line 8, col 20 ... is violated".
        found.append(("property", [m[1]] if m[1].startswith("line ") else re.findall(r"\w+", re.sub(r"\band\b", " ", m[1]))))
    if "No error has been found" in text:
        found.append(("ok", []))
    if len(found) == 1:
        a.verdict, a.names = found[0]
    elif found or exit != 0:
        a.verdict = "error"
    a.refused = a.verdict == "error" and exit in REFUSAL_STATUSES and bool(REFUSAL.search(text))

    # A checker prints an evaluation error's behaviour too, so states are read whatever the verdict is.
    for m in re.finditer(r"^State (\d+): (.*)\n((?:.+\n?)*)", text, re.M):
        a.numbers.append(int(m[1]))
        if m[2].startswith("Stuttering"):
            a.stutters = True
        else:
            a.states.append(read_state(m[3]))
    if re.search(r"is not completely specified by (?:the next-state action|action .* of the next-state relation)", text):
        # TLC ends this behaviour with the half-made state, "y = null". It belongs to the message, not to the behaviour.
        a.states = [s for s in a.states if "null" not in s.values()]
    if m := re.search(r"violated by the initial state:\n((?:.+\n?)*)", text):
        a.states.append(read_state(m[1]))
    if m := re.search(r"^Back to state (\d+)", text, re.M):
        a.back = int(m[1])
    a.printed = printed_lines(text, a.verdict)
    return a


def brief(lines):
    return f"{lines[:8]}" + (f" and {len(lines) - 8} more lines" if len(lines) > 8 else "")


def differences(want, got):
    """Two lists: differences that fail the check, and counts that are only reported.

    One worker visits the states in a fixed order, so the counts are exact even where a violation or an error stops
    the search. There a count that only one of the two prints is a note. TLC may show any loop that violates a
    liveness property, so for a loop neither the length nor the names are compared here. check_trace compares the
    names with what the printed loop violates.
    """
    if got.exit is None:
        return ["stopped at the time limit"], []
    if got.refused:
        return [f"refused with status {got.exit}"], []
    fail = [f"{k} {getattr(got, k)}, TLC {getattr(want, k)}" for k in ("verdict", "exit") if getattr(got, k) != getattr(want, k)]
    counts = [k for k in COUNTS if getattr(got, k) != getattr(want, k)]
    notes = [k for k in counts if want.verdict != "ok" and None in (getattr(got, k), getattr(want, k))]
    say = lambda names: [f"{k} {getattr(got, k)}, TLC {getattr(want, k)}" for k in names]
    if got.verdict == want.verdict:
        if got.loops != want.loops:
            fail.append(f"trace {'loops' if got.loops else 'ends'}, TLC's {'loops' if want.loops else 'ends'}")
        elif not want.loops:
            if got.names != want.names:
                fail.append(f"names {', '.join(got.names) or 'nothing'}, TLC {', '.join(want.names) or 'nothing'}")
            # Which finite behaviour TLC shows for a property of whole behaviours depends on its fingerprints.
            if len(got.states) != len(want.states) and not (want.verdict == "property" and want.exit == 12):
                fail.append(f"trace {len(got.states)} states, TLC {len(want.states)}")
        if got.states and want.states and set(got.states[0]) != set(want.states[0]):
            fail.append(f"states of {', '.join(got.states[0])}, TLC {', '.join(want.states[0])}")
    if got.printed != want.printed and want.exit != 150:     # 150: nothing was evaluated, the lines explain the parse error
        fail.append(f"printed {brief(got.printed)}, TLC {brief(want.printed)}")
    return fail + say(k for k in counts if k not in notes), say(notes)


# ---------------------------------------------------------------- processes

def run(command, folder, config, module, timeout, memory_gb=6, deadlock_off=False):
    """Run a checker in `folder`. `command` is a list, with or without {config}, {module} and {dir}."""
    if not any("{module}" in part for part in command):
        command = [*command, "-workers", "1", *(["-deadlock"] if deadlock_off else []), "-config", "{config}", "{module}"]
    argv = [p.replace("{config}", config).replace("{module}", module).replace("{dir}", str(folder)) for p in command]
    cap = None
    if not argv[0].endswith("/java"):       # a JVM reserves far more address space than it uses; -Xmx caps it
        limit = int(memory_gb * 1e9)
        cap = lambda: resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
    kept = kept_answer(argv, folder) if argv[0].endswith("/java") else None
    if kept and kept.exists():
        status, text = kept.read_text().split("\n", 1)
        return read_answer(text, int(status))
    try:
        p = subprocess.run(argv, cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
                           text=True, errors="replace", preexec_fn=cap)
    except subprocess.TimeoutExpired as e:
        out = e.stdout or b""
        return read_answer(out if isinstance(out, str) else out.decode(errors="replace"), None)
    status = p.returncode if p.returncode >= 0 else 128 - p.returncode
    if kept and p.returncode >= 0:
        part = kept.with_suffix(f".{os.getpid()}-{threading.get_ident()}")
        part.write_text(f"{status}\n{p.stdout}")
        part.replace(kept)
    return read_answer(p.stdout, status)


def kept_answer(argv, folder):
    """The file for TLC's answer in the folder $TLC_ANSWERS, by all that it depends on: the jars, the arguments and the specs.

    The checks run TLC with one worker and a fixed fingerprint and seed, so the answer to the same files is the same. Without the
    variable TLC runs every time. A run that was stopped is not kept, and neither is one that writes a file with the states.
    """
    if not os.environ.get("TLC_ANSWERS") or "-dump" in argv:
        return None
    sums = hashlib.sha256()
    for part in argv:
        sums.update(part.replace(str(folder), "@").encode() + b"\0")
    for jar in sorted((BENCH / ".tools/tlc").glob("*.jar")):
        sums.update(f"{jar.name} {jar.stat().st_size} {jar.stat().st_mtime_ns}\0".encode())
    for f in sorted(Path(folder).iterdir()):
        if f.suffix in (".tla", ".cfg"):
            sums.update(f.name.encode() + b"\0" + f.read_bytes() + b"\0")
    Path(os.environ["TLC_ANSWERS"]).mkdir(parents=True, exist_ok=True)
    return Path(os.environ["TLC_ANSWERS"]) / sums.hexdigest()


def fresh_copy(source, folder):
    """An empty `folder` with the specs of `source`. Only folders this function made are replaced."""
    mark = folder / ".made-by-blood-tla-tests"
    if folder.exists():
        if not mark.exists():
            sys.exit(f"{folder} exists and was not made by these tests; choose another --out")
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    mark.touch()
    for f in Path(source).iterdir():
        if f.suffix in (".tla", ".cfg") and "_TTrace_" not in f.name:
            shutil.copy(f, folder)
    return folder


# ---------------------------------------------------------------- reading specs

def tokens(source):
    """Split TLA+ or config text into (kind, text). Joining the texts gives the source back."""
    out, i, n = [], 0, len(source)
    other = re.compile(r'"(?:\\.|[^"\\\n])*"|\\\*[^\n]*|\\[A-Za-z]+|\s+|\.\.\.?|<-|:>|::=?|:=|\|->|==|=>|<<|>>|/\\|\\/|[0-9]+(?![A-Za-z0-9_])'
                       r'|(?:WF_|SF_)|[A-Za-z0-9_]*[A-Za-z][A-Za-z0-9_]*|.', re.S)
    while i < n:
        if source.startswith("(*", i):
            depth, j = 1, i + 2
            while depth and j < n:
                step = {"(*": 1, "*)": -1}.get(source[j:j + 2], 0)
                depth, j = depth + step, j + (2 if step else 1)
            out.append(("comment", source[i:j]))
            i = j
            continue
        text = other.match(source, i)[0]
        last = next((t for k, t in reversed(out) if k != "space"), "")
        if last in ("]", ">>") and text.startswith("_") and len(text) > 1:
            text = "_"                      # the subscript of [A]_v and <<A>>_v
        kind = ("comment" if text.startswith("\\*") else "space" if text.isspace()
                else "name" if re.fullmatch(r"\w*[A-Za-z]\w*", text) and text not in ("WF_", "SF_") else "other")
        out.append((kind, text))
        i += len(text)
    return out


def code(source):
    return [t for t in tokens(source) if t[0] not in ("space", "comment")]


def defined_names(source):
    """Every operator, variable and constant the module text defines or declares."""
    toks, names = code(source), set()
    for i, (kind, text) in enumerate(toks):
        if text in ("VARIABLE", "VARIABLES", "CONSTANT", "CONSTANTS"):
            j = i + 1
            while j < len(toks) and toks[j][0] == "name":
                names.add(toks[j][1])
                j += 1
                if j < len(toks) and toks[j][1] == "(":
                    while toks[j][1] != ")":
                        j += 1
                    j += 1
                if j >= len(toks) or toks[j][1] != ",":
                    break
                j += 1
        elif text == "==":
            j = i - 1
            if toks[j][1] in (")", "]"):
                depth = 0
                while True:
                    depth += {")": 1, "]": 1, "(": -1, "[": -1}.get(toks[j][1], 0)
                    j -= 1
                    if not depth:
                        break
            if toks[j][0] == "name":
                names.add(toks[j][1])
    return names


CONFIG_WORDS = {"SPECIFICATION": "SPECIFICATION", "INIT": "INIT", "NEXT": "NEXT", "VIEW": "VIEW", "SYMMETRY": "SYMMETRY",
                "ALIAS": "ALIAS", "POSTCONDITION": "POSTCONDITION", "CHECK_DEADLOCK": "CHECK_DEADLOCK",
                "INVARIANT": "INVARIANT", "INVARIANTS": "INVARIANT", "PROPERTY": "PROPERTY", "PROPERTIES": "PROPERTY",
                "CONSTRAINT": "CONSTRAINT", "CONSTRAINTS": "CONSTRAINT", "ACTION_CONSTRAINT": "ACTION_CONSTRAINT",
                "ACTION_CONSTRAINTS": "ACTION_CONSTRAINT", "CONSTANT": "CONSTANT", "CONSTANTS": "CONSTANT"}


def read_config(text):
    """{section: [token, ...]} for a TLC config file."""
    sections, current = {}, None
    for _, text in code(text):
        if text in CONFIG_WORDS:
            current = sections.setdefault(CONFIG_WORDS[text], [])
        elif current is not None:
            current.append(text)
    return sections


# ---------------------------------------------------------------- is a printed trace a real behaviour?

def shown_states(text):
    """What a checker prints for each state of a trace. TLC orders variables by a hash table, so their order is left out."""
    blocks = re.findall(r"^(?:State \d+: (?!Stuttering).*|.* is violated by the initial state:)\n((?:.+\n?)*)", text, re.M)
    return ["\n".join(sorted(re.split(r"\n(?=/\\ )", b.strip()))) for b in blocks]


def check_trace(folder, module, config, answer, timeout=600):
    """Ask TLC whether the printed states are a behaviour of the spec that shows the reported violation.

    A helper module walks through the printed states. TLC evaluates the spec's own Init and Next on each
    step, the config's constraints, and the violated formula at the end. TLC checks a new state before it drops the state
    for a constraint, so the last step of a trace may break one. A deadlocked state and every state of a loop may not,
    because TLC looks for those only among the states it kept. After an evaluation error only the steps are checked.
    Returns None when the trace is real, else what is wrong. For a config with an ALIAS the printed text is compared
    with TLC's instead.
    The helper uses no arithmetic: importing Integers would clash with a model that declares its own Nat.
    """
    folder = Path(folder)
    cfg = read_config((folder / config).read_text())
    tlc_says = lambda: run(tlc_command(1000), folder, config, module, timeout)
    if ("VIEW" in cfg or "SYMMETRY" in cfg) and ("CONSTRAINT" in cfg or "ACTION_CONSTRAINT" in cfg):
        # TLC finds the states of a trace again by their fingerprints and leaves out the constraints there. So its own trace
        # may be no behaviour, or end early. Then nothing but its very states is right.
        return None if answer.states == tlc_says().states else "the states are not those that TLC prints"
    if not answer.states:
        return "no trace printed"
    if answer.numbers and answer.numbers != list(range(1, len(answer.numbers) + 1)):
        return f"numbers its states {answer.numbers}"
    if "ALIAS" in cfg:                      # what it prints is no state, so the text has to be the one TLC prints
        want, got = shown_states(tlc_says().text), shown_states(answer.text)
        wrong = next((i for i in range(max(len(want), len(got))) if want[i:i + 1] != got[i:i + 1]), None)
        return None if wrong is None else f"state {wrong + 1} of the ALIAS is not what TLC prints"
    names = list(answer.states[0])
    if not names or any(list(s) != names for s in answer.states):
        return "the printed states do not all assign the same variables"
    root = module.removesuffix(".tla")
    sources = {f.stem: f.read_text() for f in folder.glob("*.tla") if f.stem not in ("BloodTrace",)}
    known = set().union(*(defined_names(s) for s in sources.values()))

    spec = cfg.get("SPECIFICATION", [None])[0]
    if spec:
        body = next((m for s in [sources[root], *sources.values()]
                     if (m := re.search(rf"^{spec}\s*==\s*(?:/\\\s*)?(\w+).*?\[\]\s*\(?\s*\[(.*?)\]_", s, re.M | re.S))), None)
        if not body:
            return f"cannot check: no Init and [][Next]_v found in {spec}"
        init, next_ = body[1], body[2]
    else:
        init, next_ = cfg["INIT"][0], cfg["NEXT"][0]

    values = sorted(model_values(cfg.get("CONSTANT", [])) - known)

    record = lambda s: "[" + ", ".join(f"{n} |-> {s[n]}" for n in names) + "]"
    same = lambda i, prime="": " /\\ ".join(f"{n}{prime} = BtStates[{i}].{n}" for n in names)
    last = len(answer.states)
    view = cfg.get("VIEW", [None])[0]
    loops = answer.verdict == "property" and answer.back
    if loops and not 1 <= answer.back <= last:
        return f"goes back to state {answer.back} of {last}"
    if answer.verdict == "property" and not (answer.back or answer.stutters) and "Temporal" in answer.text and answer.exit != 12:
        return "a liveness trace without its loop"

    invariants, properties = cfg.get("INVARIANT", []), cfg.get("PROPERTY", [])
    named = [n for n in answer.names if not n.startswith("line ")]
    if unknown := [n for n in named if n not in invariants + properties and n.split("!")[-1] not in known and not any(re.search(rf"\b{re.escape(n)}\b", s) for s in sources.values())]:
        return f"names {', '.join(unknown)}, which the config does not list"
    named = [n for n in named if n in invariants + properties]      # TLC names a part of a property by its definition
    by_state = answer.verdict == "invariant" and answer.names[0] in invariants
    by_property = answer.verdict == "property" or (answer.verdict == "invariant" and not by_state)  # PROPERTY []P
    constraints = " /\\ ".join(f"({c})" for c in cfg.get("CONSTRAINT", [])) or "TRUE"
    allowed = " /\\ ".join(f"({c})" for c in cfg.get("ACTION_CONSTRAINT", [])) or "TRUE"
    all_kept = answer.verdict == "deadlock" or answer.loops
    bad = (f"~({answer.names[0]})" if by_state else f"~ENABLED ({next_})" if answer.verdict == "deadlock" else "TRUE")
    if loops:                               # with a VIEW, states match by it only, so the loop closes on an equal view
        # Under SYMMETRY it closes on an image of the state, which is not looked for here.
        closes = "TRUE" if "SYMMETRY" in cfg else f"({view})' = btView" if view else same(answer.back, "'")
        bad = f"ENABLED (({next_}) /\\ {allowed} /\\ {closes})"

    helper = f"""---- MODULE BloodTrace ----
EXTENDS {root}, TLC
{'CONSTANTS ' + ', '.join(values) if values else ''}
VARIABLES btStep, btView
BtStates == <<
{(',' + chr(10)).join(record(s) for s in answer.states)} >>
BtAfter == <<{', '.join(str(i) for i in range(2, last + 1))}>>
BtInit == btStep = 1 /\\ {same(1)} /\\ btView = {f"IF {answer.back} = 1 THEN {view} ELSE 0" if loops and view else "0"}
BtWalk == /\\ btStep \\in DOMAIN BtAfter /\\ btStep' = BtAfter[btStep] /\\ {same("BtAfter[btStep]", chr(39))}
          /\\ btView' = {f"IF btStep' = {answer.back} THEN ({view})' ELSE btView" if loops and view else "btView"}
BtRealInit == BtInit /\\ ({init})
BtRealNext == BtWalk /\\ ({next_}) /\\ ({"FALSE" if all_kept else f"btStep' = {last}"} \\/ ({allowed}))
BtKept == ({"FALSE" if all_kept else f"btStep = {last}"}) \\/ ({constraints})
BtShown == ~(btStep = {last} /\\ ({bad}))
BtLoop == \\/ BtWalk
          \\/ btStep = {last} /\\ {f"btStep' = {answer.back} /\\ {same(answer.back, chr(39))} /\\ UNCHANGED btView" if loops else "FALSE"}
BtVars == <<btStep, btView, {', '.join(names)}>>
BtLasso == BtInit /\\ [][BtLoop]_BtVars /\\ WF_BtVars(BtLoop)
====
"""
    (folder / "BloodTrace.tla").write_text(helper)
    fixed = constants_text((folder / config).read_text()) + "".join(f"\nCONSTANT {v} = {v}" for v in values) + "\nCHECK_DEADLOCK FALSE\n"

    def ask(name, lines):
        (folder / f"BloodTrace-{name}.cfg").write_text(fixed + lines)
        return run(tlc_command(1000), folder, f"BloodTrace-{name}.cfg", "BloodTrace.tla", timeout)

    def as_tlc():
        tlc = tlc_says()
        return (answer.verdict, answer.names, shown_states(answer.text)) == (tlc.verdict, tlc.names, shown_states(tlc.text))

    walk = ask("walk", "INIT BtRealInit\nNEXT BtRealNext\nINVARIANT BtKept BtShown\n")
    if walk.verdict == "ok":
        reached = walk.distinct or 0
        if reached < last:
            return f"state {reached + 1} is not a successor of state {reached}" if reached else "state 1 is not an initial state"
        if loops:
            return "the loop does not close"
        # TLC works out a step again to print it. When that fails, its own trace ends before the violation.
        return None if by_state and as_tlc() else "the last state does not show the violation"
    if walk.verdict != "invariant":
        # A printed value may not be the value itself: an empty function prints as <<>>. Then only TLC's very states are right.
        return None if as_tlc() else f"TLC cannot evaluate the trace: {first_error(walk.text)}"
    if walk.names == ["BtKept"]:
        return f"state {len(walk.states)} is outside the constraint, so TLC never goes on from it"
    if not by_property:
        return None
    if answer.loops:
        # With a VIEW or SYMMETRY the last step ends in another state with the same key, so the printed loop is no behaviour of the
        # spec. TLC judges the properties on it all the same.
        if spec and not view and "SYMMETRY" not in cfg:
            real = ask("spec", f"SPECIFICATION BtLasso\nPROPERTY {spec}\n")
            if real.verdict != "ok":
                return f"the loop is not a behaviour of {spec}: {first_error(real.text)}"
        broken = [p for p in properties if ask(f"property-{p}", f"SPECIFICATION BtLasso\nPROPERTY {p}\n").verdict in ("property", "invariant")]
        if view and not named and not broken:       # TLC names nothing then either
            return None
        return None if named == broken else f"names {', '.join(named) or 'nothing'}, but the loop violates {', '.join(broken) or 'nothing'}"
    if view and not named:
        return None
    shown = ask("property", f"SPECIFICATION BtLasso\nPROPERTY {' '.join(named or properties)}\n")
    return None if shown.verdict in ("property", "invariant") else "the behaviour does not violate the property"


def model_values(constants):
    """The names that `X = a` and `X = {a, b}` introduce. `X <- Y` introduces none."""
    values, assigned = set(), False
    for i, t in enumerate(constants):
        after = constants[i + 1] if i + 1 < len(constants) else ""
        if t in ("=", "<-"):
            assigned = t == "="
        elif after in ("=", "<-"):
            assigned = False
        elif assigned and re.fullmatch(r"\w*[A-Za-z]\w*", t) and t not in ("TRUE", "FALSE") and after != "]":
            values.add(t)
    return values


def constants_text(config):
    """The CONSTANT sections of a config, as written."""
    out, keep = [], False
    for kind, text in tokens(config):
        if text in CONFIG_WORDS:
            keep = CONFIG_WORDS[text] == "CONSTANT"
        if keep and kind != "comment":
            out.append(text)
    return "".join(out)


def first_error(text):
    lines = [l for l in text.splitlines() if l.strip()]
    at = next((i for i, l in enumerate(lines) if l.startswith("Error:") or "***" in l), 0)
    return " ".join(lines[at:at + 4])[:300]


# ---------------------------------------------------------------- command line and report

def arguments(description, **defaults):
    p = argparse.ArgumentParser(description=description, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    p.add_argument("--checker", required=True,
                   help="the checker's command; TLC's arguments are appended, unless it holds {config} and {module}")
    p.add_argument("--out", type=Path, default=HERE / "out" / Path(sys.argv[0]).stem, help="folder for the runs and the report")
    p.add_argument("--jobs", type=int, default=defaults.get("jobs", 4), help="runs at the same time, one CPU each")
    p.add_argument("--timeout", type=int, default=defaults.get("timeout", 600), help="seconds for one run")
    p.add_argument("--memory-gb", type=float, default=6, help="address space limit of one checker run")
    p.add_argument("--only", help="comma-separated names")
    return p


def start(args):
    """Pin this process and its children to `jobs` CPUs. Two checks started together share the same CPUs."""
    cpus = sorted(os.sched_getaffinity(0))[-args.jobs:]
    os.sched_setaffinity(0, cpus)
    args.out = args.out.resolve()
    args.out.mkdir(parents=True, exist_ok=True)
    args.command = shlex.split(args.checker)
    if args.command and shutil.which(args.command[0]):
        args.command[0] = str(Path(shutil.which(args.command[0])).absolute())
    else:
        sys.exit(f"cannot run {args.command[:1]}")


def compare_all(cases, check, args):
    """Run check(case) for every case, print one line each, write the report, and return the exit status."""
    began = time.time()
    rows = []
    with ThreadPoolExecutor(args.jobs) as pool:
        for row in pool.map(check, cases):
            state = "FAIL" if row["fail"] else "pass"
            print(f"{state}  {row['name']:28} {row['got']}", flush=True)
            for text in row["fail"]:
                print(f"        differs: {text}")
            for text in row["notes"]:
                print(f"        note: {text}")
            rows.append(row)
    failed = [r["name"] for r in rows if r["fail"]]
    summary = f"{len(rows) - len(failed)} of {len(rows)} agree with TLC in {time.time() - began:.0f} s"
    print(summary + (f"; differ: {', '.join(failed)}" if failed else ""))
    report = args.out / "report.json"
    report.write_text(json.dumps({"checker": args.checker, "summary": summary, "failed": failed, "rows": rows}, indent=1))
    print(f"report: {report}")
    return 1 if failed or not rows else 0


def judge(name, want, got, folder, module, config):
    """One report row: the comparison with TLC plus, when TLC shows a behaviour, the check of the checker's own."""
    fail, notes = differences(want, got)
    if got.verdict == want.verdict and (want.verdict in ("invariant", "deadlock", "property") or want.states and got.states):
        if problem := check_trace(folder, module, config, got):
            fail.append(f"trace is not real: {problem}")
    if fail and got.verdict in ("error", "none"):
        notes = [*notes, f"output: {first_error(got.text)}"]
    return {"name": name, "want": want.line(), "got": got.line(), "fail": fail, "notes": notes, "refused": got.refused}
