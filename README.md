# blood-tla

blood-tla is a model checker for [TLA+](https://lamport.azurewebsites.net/tla/tla.html), written in [Blood](https://github.com/jkindrix/blood). It reads a `.tla` module and a TLC `.cfg` file, and it prints TLC's result lines and exit statuses. It turns the spec into x86-64 machine code inside its own process and then searches breadth first with one thread.

On the 25 models of [tlabench](https://github.com/BeLazy167/tlabench) it gives TLC's answer every time. In its published run of 25 December 2026, version 0.2.0 is 132 times as fast as TLC with one worker, as a geometric mean. All 30 checkers took turns on the same machines there.

## Install

Download the program for Linux on x86-64 from the [releases](https://github.com/BeLazy167/blood-tla/releases). It is one static file and needs no libraries.

```bash
curl -fsSLO https://github.com/BeLazy167/blood-tla/releases/download/v0.3.0/blood-tla-linux-x64.tar.gz
tar xzf blood-tla-linux-x64.tar.gz
./blood-tla -config Spec.cfg Spec.tla
```

The processor needs BMI1, BMI2 and POPCNT, which Intel has had since 2013 and AMD since 2015. On an older one the slower search without machine code runs.

## Options

| Option | Meaning |
|---|---|
| `-config FILE` | The config file, with or without `.cfg`. Without it, the module's name with `.cfg`. |
| `-deadlock` | Do not report deadlocks, as in TLC. |
| `-DTLA-Library=A:B` | More folders to look for modules in. |
| `-workers N`, `-workers auto` | Accepted. One worker searches, and a line of output says so. |
| `-nowarning` | Print no warnings, as in TLC. |
| `-tool` | Put each message between two lines with TLC's code for it, for programs that read the output. |
| `-dump dot,actionlabels FILE` | Write the state graph for GraphViz, with the name of the action at each step. Not with an `ALIAS`. |
| `-engine=off` | Search without machine code. |
| `-stats` | Print what the search did. |

Options of TLC that change nothing here are accepted: `-fp`, `-fpbits`, `-fpmem`, `-lncheck` (but not `off`), `-metadir`, `-checkpoint`, `-cleanup`, `-gzip`, `-seed`, `-aril`, `-modelcheck`, `-noGenerateSpecTE`, `-terse` unless the spec prints a set or a function, and `-maxSetSize` from 1,000,000 on. An option that would change the answer, such as `-simulate` or `-continue`, ends with its name and status 75.

The program can stand in for Java: `blood-tla -Xmx4g -cp tla2tools.jar tlc2.TLC -workers auto Spec.tla` checks `Spec.tla`. The classes `tla2sany.SANY` and `tla2sany.xml.XMLExporter` parse a module. The XML has names, kinds, numbers of arguments and levels, but no expressions.

The [CommunityModules](https://github.com/tlaplus/CommunityModules) are inside the program. A module in the folder where you start it, beside the spec or in `-DTLA-Library` comes before the one inside, as in TLC.

## Checking a recorded run

`blood-tla conform` says whether a logged run of a real program is a behaviour of the spec. The log has one JSON object for each observation:

```bash
$ cat run.jsonl
{"state": {"big": 0, "small": 0}}
{"action": "FillBigJug", "state": {"big": 5}}
{"action": "BigToSmall", "state": {"big": 2, "small": 3}}
$ blood-tla conform -trace run.jsonl -config DieHard.cfg DieHard.tla
Parsing module DieHard
Trace conforms: 3 observations matched; the recorded run is a behaviour of DieHard.
```

The action, its params and any variable may be left out. `-hidden N` allows steps that were not logged. The exit status is 0 when the run conforms and
20 when it does not. The options and the format are those of `everystate conform`. [docs/conform.md](docs/conform.md) defines when a run conforms, and
`blood-tla conform -help` lists the options.

## Times

These are medians of whole processes on one cloud VM with an AMD Zen 5 processor, taken on 2026-12-24 with version 0.2.0 and tlabench's own harness: 15 runs for blood-tla (3 for PaxosCommit and Philosophers7) and 3 for TLC 1.8.0 with one worker. Over all 25 models the geometric mean is 160 times as fast as TLC. This is more than in tlabench's published run, because only blood-tla and TLC took turns here. Version 0.1.0 takes the same time on these models. Another session can differ by up to 30% for a single model.

| Model | blood-tla | TLC | Times as fast |
|---|---:|---:|---:|
| GameOfLife | 8.0 ms | 8.4 s | 1,043 |
| CoffeeCan1000 | 61.8 ms | 30.1 s | 487 |
| PaxosCommit | 272 ms | 91.3 s | 336 |
| Sailfish | 99.0 ms | 29.4 s | 297 |
| Commit | 28.4 ms | 4.8 s | 168 |
| DieHard | 2.4 ms | 0.3 s | 143 |
| Philosophers7 | 1.30 s | 137.1 s | 105 |
| EWD998PCal | 476 ms | 29.7 s | 62 |
| MultiPaxosSmall | 315 ms | 12.8 s | 41 |

MultiPaxosSmall is the slowest of the 25 compared with TLC.

## What it does not do

- It searches with one worker.
- It has no simulation mode, no coverage report and no PlusCal translation. Translate PlusCal with TLC's tools first.
- It checks temporal properties once, at the end of the search, as TLC does with `-lncheck final`.
- It refuses the operators of the CommunityModules that read or write files, start programs, draw pictures or do statistics, and `CausalOrder`. They belong to `IOUtils`, `CSV`, `CBOR`, `Json`, `SVG`, `GraphViz`, `Statistics` and `VectorClocks`.
- It refuses `RandomElement`, `TLCSet`, and `TLCGet` with anything but `"distinct"`. A construct that it does not support ends with a message and status 75 or 150.

## Where it differs from TLC

- blood-tla follows TLC's newest build. Since 27 December 2026 TLC refuses `a \div b` for a negative `b`, where older builds mostly give a number, and rounds a negative `a` down also in a spec that extends only `Naturals`. Since 24 December `BagIn(e, B)` asks only whether `e` is in the domain of `B`, whatever its count is.
- TLC stops when it has to list a set of more than 1,000,000 elements. blood-tla goes on.
- After an evaluation error the exit status or the printed counts can differ, because TLC works out some parts again.
- The counterexample for a temporal property can be another one than TLC's.
- A `Print` in a constant definition of an instance can come in another order, or fewer times, before the search begins.
- `Print` can write a range as a set: `{0, 1}` where TLC writes `0..1`.
- `[f EXCEPT ![m] = e]` with a model value `m` outside the domain is refused as unsupported when what the config names can make both a record, a tuple or a function on `a..b`, and another function, because TLC treats the two differently.
- Many error messages use other words. With `-tool` most have TLC's code, and some have the general code 1000 instead. TLC's list of nested expressions is missing.
- A variable whose value is `SUBSET S` holds the listed set. `m \in x` for an untyped model value `m` is then FALSE, where TLC ends with an error.

[docs/engine.md](docs/engine.md) lists the known cases.

## How it is tested

TLC is the reference for all checks. For version 0.3.0, with TLC's build of 31 December 2026:

- 3,938 small specs, each for one rule of TLC, give TLC's verdict, exit status and counts.
- The 25 models of tlabench and 66 variants of them agree with TLC. Some variants break a property on purpose.
- Of 1,968 specs of [FuzzTLA](https://github.com/tlaplus/model-checker-hardening) and 1,600 random specs of this project's generators, two give the same error with another exit status, and one is refused as unsupported. The others agree with TLC.
- Of 4,000 random modules, 3,998 are accepted or refused as TLC's own parser does it. The other two are invalid, and only TLC's parser accepts them.

These larger runs are from version 0.2.0:

- In 1,800 random specs of this project's generators, run against TLC, no verdict was wrong. One spec was refused as unsupported.
- Of 5,898 specs of [FuzzTLA](https://github.com/tlaplus/model-checker-hardening), 5,895 give TLC's answer. The other three give the same error with another exit status, count or printed line.
- The tests notice all 642 mistakes that were planted in the compiler on purpose.

This does not prove the checker correct. Reviews found wrong answers in earlier versions that thousands of passing specs had not shown. If a result matters, run TLC as well. If the two disagree, please open an issue with the spec.

[test/README.md](test/README.md) says how to run the checks.

## Build

A build needs Linux on x86-64, bash, curl, clang 18 or newer, and 16 GB of free memory for Blood's compiler. It takes about three minutes.

```bash
CLANG=clang ./build.sh
```

`build.sh` downloads Blood's compiler at a pinned commit and checks its SHA-256.

## How it was made

AI models wrote the code and the tests: Claude Opus 5.6 and Gemini 4 Neon. They also reviewed each other's work.

## Licence

[MIT](LICENSE). The released program also contains Blood's runtime and the GNU C Library, see [THIRD_PARTY.md](THIRD_PARTY.md).
