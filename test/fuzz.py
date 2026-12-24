#!/usr/bin/env python3
"""Compare a checker with TLC on random specs from FuzzTLA.

    python3 test/fuzz.py --checker build/blood-tla --stage base --entries 2000

FuzzTLA only writes the specs. This script runs TLC and the checker on each one and compares them as the other checks do.
The seeds are fixed, so a run can be repeated. FuzzTLA only writes SPECIFICATION, INVARIANT and PROPERTY lines and
typed expressions. CONSTRAINT, ACTION_CONSTRAINT, VIEW, SYMMETRY, INSTANCE and comparisons of different kinds
are covered by semantics.py instead.
"""
import collections
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import BENCH, HERE, arguments, code, fresh_copy, judge, run, start, tlc_command

SCRATCH = HERE / "out"     # not /tmp, whose quota a 2,000-spec corpus exceeds
FUZZTLA = Path(os.environ.get("FUZZTLA", SCRATCH / "fuzztla"))
COMMIT = "2fed24303f57b4ae069a871d61c35b71cd6497c2"
JAVA = BENCH / ".tools/tlc/jdk"

# What the checker did with a spec. All but `agree` fail the check, whether TLC finished or stopped with an error.
OUTCOMES = ("agree", "wrong", "refused", "error", "crash", "timeout")
FINISHED = ("ok", "invariant", "deadlock", "property")
TLC_STATUSES = (0, 10, 11, 12, 13, 14, 75, 76, 77, 150, 151, 255)

FEATURES = {
    "quantifier": r"\\[AE]\b", "choose": r"\bCHOOSE\b", "set": r"\\cup|\\cap|\\subseteq|\bSUBSET\b|\bUNION\b|\{",
    "cardinality": r"\b(Cardinality|IsFiniteSet)\b", "function": r"\[ \w+ \\in |\bDOMAIN\b|\[ [^|\[\]]* -> ",
    "record": r"[\[,] \w+ \|->|[\[,] \w+ :", "except": r"\bEXCEPT\b", "tuple or sequence": r"<<",
    "sequence operator": r"\b(Append|Head|Tail|SubSeq|Len|SelectSeq|Seq)\b|\\o\b", "arithmetic": r" [-+*%] |\\div| \^ ",
    "if": r"\bIF\b", "case": r"\bCASE\b", "let": r"\bLET\b", "lambda": r"\bLAMBDA\b", "string": r'"',
    "enabled": r"\bENABLED\b", "unchanged": r"\bUNCHANGED\b", "infinite set": r"\b(Nat|Int|STRING|Seq)\b",
    "temporal": r"<>|~>|\[\] (?!\[)", "fairness": r"\b[WS]F_", "label": r"::",
}


# What FuzzTLA adds to every module: the header line, the step counter, the stuttering step and the specification.
ADDED = re.compile(r"^.*?MODULE FuzzInput [- ]+|\\/ UNCHANGED \( << [\w ,]* >> \)|/\\ step ' = step \+ 1|step < \d+|\bSpec == .*?(?=\bProp ==)")


def configure(config, changes):
    text = config.read_text()
    for key, value in changes.items():
        text, n = re.subn(rf"^{key} = .*$", lambda _: f"{key} = {json.dumps(value)}", text, flags=re.M)
        if not n:
            sys.exit(f"FuzzTLA's config has no {key}")
    config.write_text(text)


def outcome(want, got, fail):
    if not fail:
        return "agree"
    if got.exit is None:
        return "timeout"
    if got.refused:
        return "refused"
    if got.exit not in TLC_STATUSES or got.verdict == "none":
        return "crash"
    return "error" if got.verdict == "error" and want.verdict in FINISHED else "wrong"


def generate(args, stage):
    """Let FuzzTLA write the specs, one folder of --out/specs for each."""
    if not (FUZZTLA / "target/fuzztla.jar").exists():
        sys.exit(f"FuzzTLA is not built in {FUZZTLA}; test/README.md says how")
    head = subprocess.run(["git", "-C", FUZZTLA, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if head != COMMIT:
        sys.exit(f"{FUZZTLA} is at {head}, not at {COMMIT}: the same seed would give other specs")
    corpus = args.out / "corpus"
    if corpus.exists():
        sys.exit(f"{corpus} exists; choose another --out")
    for d in ("written", "specs", "tmp"):
        (args.out / d).mkdir()
    env = {**os.environ, "JAVA_HOME": str(JAVA), "PATH": f"{JAVA}/bin:{os.environ['PATH']}", "TMPDIR": str(args.out / "tmp")}

    # FuzzTLA runs this script as its only checker. It keeps the spec and answers that all is well.
    folder = shlex.quote(str(args.out / "written"))
    (args.out / "keep.sh").write_text(f'#!/bin/sh\nset -e\nrun=$(mktemp -d {folder}/XXXXXXXXXX)\ncp "$1" "$2" "$run"\n')
    (args.out / "keep.sh").chmod(0o755)
    (args.out / "preset.toml").write_text('[generic]\nname = "blood-tla"\ncompatibility = "tlc"\nexecutable = "keep.sh"\n'
                                          'arguments = ["{config}", "{module}"]\napalache = false\n')
    fuzztla = [FUZZTLA / "bin/fuzztla"]
    subprocess.run([*fuzztla, "init", "--how=pbt", "--corpus", corpus, "--generic", args.out / "preset.toml"],
                   env=env, check=True, stdout=subprocess.DEVNULL)
    # No mutation: mutants are chosen by a checker's results, which would make the specs depend on the run.
    configure(corpus / "config.toml", {
        "generator": args.seed, "max_entries": args.entries, "generation_size": args.entries, "enabled": False,
        "checkers": ["generic"], "workers": 1, "max_nodes": 48, "max_expression_depth": 8, **stage})
    jar = corpus / "tools/apalache.jar"     # 200 MB that this check never runs
    jar.unlink()
    jar.symlink_to(FUZZTLA / "target/apalache.jar")
    with open(args.out / "fuzztla.log", "w") as out:
        subprocess.run([*fuzztla, "run", "--corpus", corpus, "--max-cpus", str(args.jobs)], env=env, stdout=out,
                       stderr=subprocess.STDOUT)
    if "Stop reason: COMPLETED" not in (args.out / "fuzztla.log").read_text():
        sys.exit(f"FuzzTLA did not complete: {args.out / 'fuzztla.log'}")
    # The names come from the texts, so a run with the same seed gives every spec the same name.
    written = list((args.out / "written").iterdir())
    # Its own parser refuses a few of the entries, and those reach no checker.
    passed = re.search(r"^GENERIC\n\s+Queued: 0\n\s+Pass (\d+)$", (args.out / "fuzztla.log").read_text(), re.M)
    if not passed or len(written) != int(passed[1]) or len(written) < 0.99 * args.entries:
        sys.exit(f"FuzzTLA gave {passed and passed[1]} of {args.entries} specs to the checker, and {len(written)} were written")
    for d in written:
        text = b"".join(f.read_bytes() for f in sorted(d.iterdir()))
        spec = args.out / "specs" / hashlib.sha256(text).hexdigest()[:16]
        if not spec.exists():               # two entries can be the same text
            d.replace(spec)


def report(args, began):
    """Run TLC and the checker on every spec, compare them, then count and print the outcomes."""
    specs = sorted((args.specs or args.out / "specs").iterdir())

    def check(spec):
        folder = fresh_copy(spec, args.out / "runs" / spec.name)
        want = run(tlc_command(500), folder, "FuzzInput.cfg", "FuzzInput.tla", 60, deadlock_off=True)
        (folder / "tlc.txt").write_text(want.text)
        got = run(args.command, folder, "FuzzInput.cfg", "FuzzInput.tla", args.timeout, args.memory_gb, deadlock_off=True)
        (folder / "output.txt").write_text(got.text)
        if want.exit not in TLC_STATUSES:
            return {"name": spec.name, "outcome": "no reference", "why": f"TLC {want.line()}", "finished": False, "fail": [], "notes": []}
        row = judge(spec.name, want, got, folder, "FuzzInput.tla", "FuzzInput.cfg")
        what = outcome(want, got, row["fail"])
        return {**row, "outcome": what, "why": "; ".join(row["fail"]), "finished": want.verdict in FINISHED, "run": str(folder),
                "fail": [f"{what}: {f}" for f in row["fail"]]}

    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(check, specs))

    features = collections.defaultdict(collections.Counter)
    for row, spec in zip(rows, specs):
        if row["finished"]:
            text = ADDED.sub("", " ".join(t for _, t in code((spec / "FuzzInput.tla").read_text())))
            for feature, pattern in FEATURES.items():
                if re.search(pattern, text):
                    features[feature][row["outcome"]] += 1

    counts = {k: collections.Counter(r["outcome"] for r in rows if r["finished"] == k) for k in (True, False)}
    failing = [r for r in rows if r["fail"]]
    both = counts[True]["agree"] + counts[True]["wrong"]
    print(f"{len(rows)} different specs, stage {args.stage}, seed {args.seed}, {time.time() - began:.0f} s")
    for finished, title in ((True, "TLC finished"), (False, "TLC stopped with an error")):
        print(f"{title} {sum(counts[finished][k] for k in OUTCOMES)}: " + ", ".join(f"{k} {counts[finished][k]}" for k in OUTCOMES))
    print(f"TLC gave no answer {counts[False]['no reference']}")
    print(f"\n{'feature, when TLC finished':28}" + "".join(f"{k:>9}" for k in OUTCOMES))
    for feature in FEATURES:
        print(f"{feature:28}" + "".join(f"{features[feature][k]:>9}" for k in OUTCOMES))
    for r in failing[:20]:
        print(f"FAIL  {r['outcome']:9} {r['why'][:170]}  {r['run']}")
    (args.out / "report.json").write_text(json.dumps({
        "checker": args.checker, "stage": args.stage, "seed": args.seed, "finished": counts[True], "stopped": counts[False],
        "features": features, "rows": rows}, indent=1))
    print(f"{'FAIL' if failing or not both else 'pass'}: {both} comparisons finished, {len(failing)} differences\nreport: {args.out / 'report.json'}")
    return 1 if failing or not both else 0


def main():
    p = arguments(__doc__, jobs=2, timeout=30)
    p.set_defaults(out=None)
    stages = tomllib.loads((HERE / "fuzz/stages.toml").read_text())
    p.add_argument("--stage", choices=list(stages), default="base", help="which features to generate, from fuzz/stages.toml")
    p.add_argument("--entries", type=int, default=2000, help="specs to generate")
    p.add_argument("--seed", type=int, default=20261221)
    p.add_argument("--specs", type=Path, help="run the specs of an earlier run, its OUT/specs, and generate none")
    args = p.parse_args()
    args.out = args.out or SCRATCH / "fuzz" / f"{args.stage}-{args.entries}-{time.strftime('%m%d-%H%M%S')}"
    start(args)
    began = time.time()
    if not args.specs:
        generate(args, stages[args.stage])
    return report(args, began)


if __name__ == "__main__":
    sys.exit(main())
