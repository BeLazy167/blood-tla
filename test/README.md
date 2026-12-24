# Tests

Five checks compare a TLA+ checker with Java TLC. TLC's answer is always the reference. Each check takes the
checker's command, prints one line per case, writes `report.json`, and exits with 0 only when nothing differs.

```sh
C="build/blood-tla"
python3 test/models.py    --checker "$C" --set stage1     # the benchmark's models against TLC's recorded runs
python3 test/semantics.py --checker "$C"                  # tiny specs, one rule of TLC each
python3 test/variants.py  --checker "$C" --set stage1     # the models with other constants and other names
python3 test/fuzz.py      --checker "$C" --stage base --entries 2000
python3 test/faults.py    --checker "$A_CORRECT_CHECKER"  # add --fuzz --jobs 2 for the fuzz check
```

The command gets `-workers 1 -config X.cfg X.tla` appended. A checker with other arguments names them itself, as in
`--checker "probe {module} {config}"`. `--only A,B` picks cases, and `--jobs` sets the number of CPUs. Every check
pins itself to the last `--jobs` CPUs it may use, so two checks started together share them.

`--set` is `stage1` (five models), `safety` (no temporal property) or `all` (25 models).

Four more compare parts of the program with TLC directly. The first two:

```sh
python3 test/options.py   --checker "$C"      # the command line: options, folders and arguments for Java
python3 test/community.py --checker "$C"      # every operator of the CommunityModules, in both searches
```

And two compare what other programs read:

```sh
python3 test/tool.py  --checker "$C"          # the messages of -tool, one spec for each outcome; --models for the 25 models
python3 test/graph.py --checker "$C"          # the graph of -dump, and the names and levels in SANY's XML
```

`community/MODULE.txt` holds one expression on each line. `community.py` fails when an operator of a module has no line there.
With `TLC_ANSWERS=FOLDER` in the environment, TLC's answer to the same files and arguments is kept there and not worked out again.

## What is compared

The verdict, the exit status and the lines that Print and PrintT write must always be equal. The rest depends on TLC's answer:

| TLC's answer | Must also be equal | Reported only |
|---|---|---|
| no error | generated, distinct, left on queue, depth | |
| invariant, deadlock, or a property that a finite trace violates | the counts that both print, the violated name, trace length and variables, and the trace must be real | a count that only one prints |
| a property that a loop violates | the counts that both print, the variables, and the trace must be real | a count that only one prints |
| error | the counts that both print, trace length and variables, and the trace must be real | a count that only one prints |

**Counts after a violation** are exact because both run with one worker, which visits the states in a fixed order. TLC's five
recorded runs of each violating model agree. A checker that visits states in another order than TLC fails here.

**The name.** When several invariants fail in one state, TLC names the first in the config's order, and an invariant before a
property. TLC names an unnamed action property by its place in the module.

**A loop** has no fixed length or names: TLC's own recorded runs of ReplicatedLogLive print 4, 5 or 6 states and name one or two
properties. So the checker must name exactly the properties that its own loop violates.

**A real trace.** `check_trace` in `common.py` writes the printed states into a helper module. TLC then evaluates the
spec's own Init and Next on every step, and the violated formula at the end. The last step of a trace may break a CONSTRAINT or
an ACTION_CONSTRAINT, because TLC checks a new state before it drops the state. No other step may, and no step of a
deadlock or a loop. A loop must satisfy the whole specification, fairness included. With a VIEW the two ends of a loop are equal
only under the VIEW, so fairness is not checked there.

**Printed lines** are the lines before the first error that are not TLC's own messages. A new message of the checker's own
therefore fails until `OWN_LINE` in `common.py` lists it. After a violation, lines that start with `<<` count too.

**A refusal** is status 75, 150 or 151 with "unsupported" or "not supported" in the output. It is named as such and fails.

**With a VIEW or SYMMETRY and a constraint** the states must be the very ones that TLC prints. TLC finds the states of a trace again by
their fingerprints and leaves out the constraints there, so its own trace may be no behaviour, or end early.

## What the checks cannot see

- The text of an error message, and the state TLC prints with "While working on the initial state". An error of another
  kind with the same status, counts and trace passes.
- The action named next to each state of a trace, and warnings.
- A count that the checker does not print after a violation or an error. It is a note.
- The half-made state that TLC shows when Next leaves a variable without a value.
- Fairness of a loop when the config has a VIEW. A trace under an ALIAS is only compared with the text TLC prints.
- What Next prints before a loop is reported. TLC runs the steps of its own loop again there, and its loop may be another one.
- That TLC also looks for a violated temporal property while it still searches, at a moment that depends on the clock, and
  then prints smaller counts. The checks turn that off with `-lncheck final`.
- More than one worker, and the speed and memory of a run below its limits.
- A mistake that TLC makes itself.

## The code generator

`python3 test/engine.py` needs no TLC. It builds `test/engine/engine.blood` with the modules in `src` and runs its checks: the
operations, the machine code, calls into Blood, shapes, and the table of visited states. With the driver it takes about four
minutes on 4 CPUs. `--faults` plants one fault at a time in a copy of the sources and expects a check to fail. That takes several
minutes. Run it after a change to these tests.

`python3 test/repeat.py bin/blood-tla` runs each spec of `semantics/` twice, and with `--models` the 25 models. Both runs have to do the
same work: as many operations, bytes and asks. Tables that hash an address made that differ from run to run, so `mem.blood` places all memory
at fixed addresses. `engine.py` runs it too.

`engine.py` also builds the checker and runs `driver.py`, which compares the search by the engine with the search by the
evaluator on every spec of `semantics/`, byte for byte and in 19 ways. `python3 test/driver.py bin/blood-tla --specs OUT/specs`
does the same for the random specs of an earlier run of `fuzz.py`.

`python3 test/compiled.py bin/blood-tla --properties` compares both searches on random specs with fairness, properties of steps,
temporal formulas of every form and ENABLED. With `--only-write --keep FOLDER` it writes them, and `semantics.py --cases FOLDER`
compares them with TLC.

`python3 test/liveness.py bin/blood-tla` writes random small specs with every form of temporal formula, and compares TLC, the
definition of the formulas, and the checker by the evaluator, compiled, and in the general way that takes no short cut. It also
judges every behaviour that the checker prints. Where TLC and the definition disagree it says so.

`engine.py --faults property:` plants the faults in how properties are checked, all in one program, and `--faults apart:` only those in
the functions that ask about each step (the way `ica`). TLC answers the specs in
`engine/apart/` in another way, so only the two searches are compared on them.

`python3 test/recalled.py bin/blood-tla` does the same for operators that use themselves, functions whose domain changes, bags,
sets of records that are too many for a bit each, and ranges and stored sets that a step goes through. Its specs in `semantics/`
are `deep_*`, `grow_*`, `bag_*`, `held_*`, `select_*`, `init_*`, `either_*` and `member_*`.

`python3 test/keys.py bin/blood-tla` does the same for the keys of states: the specs of `semantics/` with a VIEW or SYMMETRY, and random
ones, which `compiled.py --keys` writes. `--rules` compares how many keys the tables gave and how many a helper did with the numbers
written there. `engine.py --faults keys` plants 39 faults in the tables, the order, the keys and the counts, all in one program.
`--orbits 100` writes 100 symmetric specs, takes TLC's states without SYMMETRY, counts in Python how many classes the permutations make of
them, and compares that with the distinct states we report. This test uses neither our keys nor TLC's.

`python3 test/names.py --checker "bin/blood-tla -DTLA-Library=..."` compares the order of the variables with the one of TLC's parser, on the
specs, the models and 200 generated modules. The order decides which image is the lowest one under a VIEW.

`python3 test/levels.py bin/blood-tla` compares which modules are refused with TLC's parser itself, on 4,000 random ones in 20 seconds. See section 18 of docs/engine.md.
`--faults` builds the parser alone, `test/parser/parser.blood`, with mistakes planted in the level check, and shows which specs and how many
random modules notice each. Every mistake has to be noticed.

`python3 test/instances.py --checker bin/blood-tla` compares random specs with TLC whose instances stand in each other, with `LET`, `LAMBDA`, `@`,
recursion and `Print` in them, and actions, fairness and properties that go through them. One kind has `EXCEPT` with arguments that do not
fit. `--kinds` picks some of the kinds. About 6% of the specs of `compiled.py` have a `LET`
operator in an instance with two parameters or more.

`python3 test/primed.py --checker bin/blood-tla` compares random specs with TLC whose operators put a prime on what they are given.

`python3 test/opened.py` builds the program with its own check of the names in opened instances, see section 19 of docs/engine.md, and runs all specs with an
`INSTANCE`. `--faults` plants mistakes in it: some have to be noticed, and others, which only forget what is kept, may change no answer.

## Recorded runs

`python3 test/conform.py bin/blood-tla` tests `blood-tla conform`, for which TLC has no command. [docs/conform.md](../docs/conform.md) defines the
right answer. The test has 159 cases by hand on one spec, more than 900 logs on the small specs of `conform_forms.py`, 1,000 damaged logs, long
runs with 600 and 5,000 actors, and random small specs with logs of their own behaviours. For those it works out the definition in Python on the whole
graph of states, and it checks every behaviour that `-json -behavior` prints.

`conform_forms.py` has the cases that the review of 2026-12-23 found, the review's own files as well, and their neighbours. Every second random spec comes from
`conform_trees.py`: its Next is a random tree of CASE, LET, `[A]_v`, `<<A>>_v`, `\A`, `=>`, tuple patterns, operators that are passed on, actions that use
themselves, several actions with one name, arguments without a value, uses that are not followed, a VIEW, and invariants that are no booleans.
An error and a use that is not followed can both end such a run, and then either status counts as right.

- `--everystate PROGRAM --tlc 15` also runs everystate. TLC then checks a trace spec for each case where the two differ and for the first 15.
  For the first 15 trees it prints every step of the spec, to compare them with those that Python worked out.
  This needs `$TLABENCH`. About 100 runs of TLC take 80 seconds, so give each of several runs its own `--seed` and `--out`.
- `--real FOLDER` checks the logs of real programs in that folder.
- `--only faults` plants 58 mistakes in one program, with the option `-fault`, and expects a case to notice each. It says which case by hand and which random one
  did. It builds that program first.

## The shapes of the variables

`python3 test/shapes.py --checker "bin/blood-tla -DTLA-Library=..." --specs OUT/specs` runs the semantics specs, the 25 models and
up to 500 random specs with the search for shapes. The output must not change by a byte, the search by the engine on those
shapes must give the same output, and every value must come out of its bits as it went in. It counts the shapes that were too
small. `--sets semantics` picks one of the three. The models need `--timeout 900` to run to their end.

`engine.py` compares the shapes of the small specs in `engine/infer/` with the `.txt` file beside each. After a change to the
analysis that finds other shapes, work out by hand whether they are right before you write them down.

## Fuzzing

FuzzTLA only writes the specs. `fuzz.py` runs TLC and the checker on each one, both with `-deadlock`, and compares them as
above, whether TLC finishes or stops with an error. `fuzz/stages.toml` lists what FuzzTLA may generate in each stage. The report
counts the outcomes per feature. `--specs OUT/specs` runs the specs of an earlier run again.

Only about a quarter of the generated specs finish in TLC; the others stop with an error such as `Head(<<>>)`. Read
the number of finished comparisons, not the number of specs. In the base stage nearly every violation is in an initial state,
so longer traces are tested by the other checks. No spec has a LAMBDA, and the base stage has no ENABLED;
`semantics/` has both.

FuzzTLA writes only SPECIFICATION, INVARIANT and PROPERTY lines, and typed expressions. `semantics/` covers CONSTRAINT,
ACTION_CONSTRAINT, VIEW, SYMMETRY, INSTANCE, deadlock and comparisons of different kinds.

A run needs FuzzTLA in `$FUZZTLA` (default `test/out/fuzztla`), built once with JDK 25 and
Maven 3.9.10 or newer:

```sh
git clone https://github.com/tlaplus/model-checker-hardening "$FUZZTLA"
git -C "$FUZZTLA" checkout 2fed24303f57b4ae069a871d61c35b71cd6497c2
(cd "$FUZZTLA" && mvn -q package -DskipTests)
```

The models, TLC and its recorded runs come from the benchmark folder, `$TLABENCH`.
