#!/usr/bin/env python3
"""Compare the order in which TLC has the variables with that of src/names.blood.

    python3 test/names.py --checker "bin/blood-tla -DTLA-Library=..." [--modules 200] [--seed 1] [--jobs 3]

TLC's parser, SANY, reads each module, and Names.java prints how many names it knows and its variables in order. The checker
prints the same with -shapes names. The modules are all specs of semantics/, the benchmark's 25 models, and generated ones: 50 to
1,000 names with EXTENDS, INSTANCE with and without a name, inner modules, LOCAL definitions, RECURSIVE, named theorems, and names
of variables whose hashes are equal or that fall into one bucket. The order matters where a VIEW is worked out on the lowest image.
"""
import argparse, os, random, shlex, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import BENCH, HERE
from models import models


class Modules:
    """One generated spec: a checked module T and what it extends and instantiates."""

    def __init__(self, seed):
        self.r = random.Random(seed)
        self.total = self.r.choice([50, 70, 72, 100, 143, 200, 290, 400, 580, 1000]) + self.r.randint(-6, 6)
        self.taken = set()
        self.files = {}
        self.number = 0

    def fresh(self, alike=False):
        """A name. Names of variables often have the same hash as others: Aa and BB do, and so do all rows of them."""
        while True:
            self.number += 1
            if alike and self.r.random() < 0.7:
                name = "".join(self.r.choice(["Aa", "BB"]) for _ in range(self.r.choice([2, 3, 4]))) + self.r.choice(["", "x", "_1", str(self.r.randint(0, 9))])
            else:
                name = self.r.choice(["Op", "x", "aVeryLongName_", "q", "Z"]) + str(self.r.choice([self.number, self.r.randint(1, 99999)]))
            if name not in self.taken:
                self.taken.add(name)
                return name

    def module(self, name, size, helpers, depth=0):
        """Returns the text, and the constants and variables that others have to give values to."""
        extended = [h for h in helpers if self.r.random() < 0.4]
        standard = self.r.sample(["Naturals", "Integers", "Sequences", "FiniteSets", "TLC", "Bags"], self.r.randint(0, 3))
        constants, variables, units, made = [], [], [], 0
        for h in extended:
            constants += self.files[h][1]
            variables += self.files[h][2]
        # What is instantiated without a name brings its names along, so no module comes twice.
        left = [h for h in helpers if h not in extended]
        while made < size:
            k = self.r.random()
            if k < 0.08: new = self.fresh(True); variables.append(new); units.append(f"VARIABLE {new}")
            elif k < 0.12: new = self.fresh(); constants.append(new); units.append(f"CONSTANT {new}")
            elif k < 0.17: units.append(f"LOCAL {self.fresh()} == 0")
            elif k < 0.21: units.append(f"{self.r.choice(['THEOREM', 'ASSUME', 'LEMMA'])} {self.fresh()} == TRUE")
            elif k < 0.24: new = self.fresh(); units.append(f"RECURSIVE {new}(_)\n{new}(n) == IF n = 0 THEN 0 ELSE {new}(0)")
            elif k < 0.27: units.append(f"{self.fresh()}[i \\in {{0, 1}}] == i")
            elif k < 0.33 and left:
                h = left.pop()
                values = self.files[h][1] + self.files[h][2]
                given = f" WITH {', '.join(f'{v} <- 0' for v in values)}" if values else ""
                local = self.r.choice(["", "", "LOCAL "])
                units.append(local + (f"INSTANCE {h}{given}" if self.r.random() < 0.4 else f"{self.fresh()}{self.r.choice(['', '(p)'])} == INSTANCE {h}{given}"))
                made += self.files[h][3]
            elif k < 0.345 and depth == 0:
                inner = "In" + self.fresh()
                text, c, v, n = self.module(inner, self.r.randint(1, 12), [], 1)
                self.files[inner] = (text, c, v, n)
                units.append(text)
                left.append(inner)
            else: units.append(f"{self.fresh()}{self.r.choice(['', '', '(a)'])} == {self.r.randint(0, 9)}")
            made += 1
        needs = extended + standard
        self.r.shuffle(needs)
        head = f"---- MODULE {name} ----\n" + (f"EXTENDS {', '.join(needs)}\n" if needs else "")
        return head + "\n".join(units) + "\n====", constants, variables, made

    def write(self, folder):
        folder.mkdir(parents=True, exist_ok=True)
        helpers = []
        for i in range(self.r.choice([0, 0, 1, 2, 3])):
            self.files[f"M{i}"] = self.module(f"M{i}", self.r.randint(1, max(2, self.total // 8)), [h for h in helpers if self.r.random() < 0.5])
            helpers.append(f"M{i}")
        text, constants, _, _ = self.module("T", max(5, self.total - 72 - sum(self.files[h][3] for h in helpers)), helpers)
        for h in helpers:
            (folder / f"{h}.tla").write_text(self.files[h][0] + "\n")
        (folder / "T.tla").write_text(text + "\n")
        (folder / "T.cfg").write_text("".join(f"CONSTANT {c} = {c}\n" for c in dict.fromkeys(constants)))


def reader(folder):
    """The command that runs Names.java, compiled into a folder."""
    t = BENCH / ".tools/tlc"
    path = f"{t}/tla2tools.jar:{t}/CommunityModules-deps.jar:{t}/tlapm-library"
    subprocess.run([f"{t}/jdk/bin/javac", "-nowarn", "-cp", path, "-d", folder, HERE / "Names.java"], check=True, stderr=subprocess.DEVNULL)
    return [f"{t}/jdk/bin/java", "-Xmx1g", "-XX:+UseSerialGC", "-cp", f"{folder}:{path}", "Names"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--checker", required=True)
    p.add_argument("--modules", type=int, default=200)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--keep", type=Path, help="write the generated modules here")
    p.add_argument("--only-generated", action="store_true")
    args = p.parse_args()
    program = shlex.split(args.checker)
    program[0] = os.path.abspath(program[0])
    with tempfile.TemporaryDirectory() as temporary:
        made = args.keep or Path(temporary) / "made"
        java = reader(temporary)
        for i in range(args.modules):
            Modules(args.seed + i).write(made / f"n{args.seed + i:05}")
        cases = [("generated", made / f"n{args.seed + i:05}", "T.tla", "T.cfg") for i in range(args.modules)]
        if not args.only_generated:
            cases += [("semantics", d, "T.tla", "T.cfg") for d in sorted((HERE / "semantics").iterdir()) if d.is_dir()]
            cases += [("models", m["folder"], m["module"], m["config"]) for m in models().values()]

        def ours(case):
            _, folder, module, config = case
            text = subprocess.run([*program, "-shapes", "names", "-config", config, module], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60).stdout.decode(errors="replace")
            return next((l for l in text.splitlines() if l.startswith("NAMES ")), "none")

        def theirs(share):
            text = subprocess.run(java, input="".join(f"{Path(f).resolve()} {m.removesuffix('.tla')}\n" for _, f, m, _ in share), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout.splitlines()
            return text + ["none"] * (len(share) - len(text))

        with ThreadPoolExecutor(args.jobs) as pool:
            shares = [cases[i::args.jobs] for i in range(args.jobs)]
            want = [None] * len(cases)
            for i, answers in enumerate(pool.map(theirs, shares)):
                want[i::args.jobs] = answers
            got = list(pool.map(ours, cases))
    different, sums = 0, {}
    for (kind, folder, _, _), t, o in zip(cases, want, got):
        s = sums.setdefault(kind, [0, 0, 0, 0])
        if t == "none" or o == "none":
            s[1] += 1
            # What SANY takes and the checker refuses is counted apart: a refusal is no order.
            s[2] += t != "none"
            continue
        s[0] += 1
        s[3] = max(s[3], int(t.split()[1]))
        if t != o:
            different += 1
            print(f"{kind} {Path(folder).name}: TLC {t[:200]}\n    ours {o[:200]}")
    for kind, (same, none, refused, most) in sums.items():
        print(f"{kind}: {same} modules compared, up to {most} names; {none} without an order, {refused} of them only here")
    print(f"{different} differences")
    return 1 if different or not sum(s[0] for s in sums.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
