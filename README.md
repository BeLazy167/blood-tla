# blood-tla

blood-tla is a model checker for [TLA+](https://lamport.azurewebsites.net/tla/tla.html), written in [Blood](https://github.com/jkindrix/blood). It reads a `.tla` module and a TLC `.cfg` file, and it prints TLC's result lines and exit statuses. It turns the spec into x86-64 machine code inside its own process and then searches breadth first with one thread.

On the 25 models of [tlabench](https://github.com/BeLazy167/tlabench) it gives TLC's answer every time. In its published run it is 162 times as fast as TLC with one worker, as a geometric mean.

## Install

Download the program for Linux on x86-64 from the [releases](https://github.com/BeLazy167/blood-tla/releases). It is one static file and needs no libraries.

```bash
curl -fsSLO https://github.com/BeLazy167/blood-tla/releases/download/v0.1.0/blood-tla-linux-x64.tar.gz
tar xzf blood-tla-linux-x64.tar.gz
./blood-tla -config Spec.cfg Spec.tla
```

The processor needs BMI1, BMI2 and POPCNT, which Intel has had since 2013 and AMD since 2015. On an older one the slower search without machine code runs.

## Options

| Option | Meaning |
|---|---|
| `-config FILE` | The config file. Without it, the module's name with `.cfg`. |
| `-deadlock` | Do not report deadlocks, as in TLC. |
| `-DTLA-Library=A:B` | More folders to look for modules in, such as the CommunityModules. |
| `-workers 1` | Accepted for TLC's sake. Any other number is refused. |
| `-engine=off` | Search without machine code. |
| `-stats` | Print what the search did. |

## Times

These are medians of whole processes on one cloud VM with an AMD Zen 4 processor, taken on 2026-12-22 with version 0.1.0. TLC 1.8.0 ran in the same session with one worker. Another session can differ by up to 30% for a single model. The times come from a script of this project, not from tlabench's published run.

| Model | blood-tla | TLC | Times as fast |
|---|---:|---:|---:|
| GameOfLife | 12.3 ms | 14.9 s | 1,214 |
| CoffeeCan1000 | 90.7 ms | 57.5 s | 634 |
| DieHard | 1.6 ms | 0.7 s | 476 |
| PaxosCommit | 434 ms | 164 s | 379 |
| Sailfish | 174 ms | 58.0 s | 334 |
| Commit | 37.6 ms | 8.3 s | 220 |
| Philosophers7 | 2.18 s | 257 s | 118 |
| EWD998PCal | 797 ms | 51.2 s | 64 |
| MultiPaxosSmall | 557 ms | 25.7 s | 46 |

MultiPaxosSmall is the slowest of the 25 compared with TLC.

## What it does not do

- It searches with one worker.
- It has no simulation mode, no coverage report, no state graph export and no PlusCal translation. Translate PlusCal with TLC's tools first.
- It checks temporal properties once, at the end of the search, as TLC does with `-lncheck final`.
- It refuses `RandomElement`, `TLCGet` and `TLCSet`. A construct that it does not support ends with a message and status 75 or 150.

## Where it differs from TLC

- TLC stops when it has to list a set of more than 1,000,000 elements. blood-tla goes on.
- After an evaluation error the exit status or the printed counts can differ, because TLC works out some parts again.
- The counterexample for a temporal property can be another one than TLC's.
- Many error messages use other words.

[docs/engine.md](docs/engine.md) lists the known cases.

## How it is tested

TLC is the reference for all checks. For version 0.1.0:

- 3,637 small specs, each for one rule of TLC, give TLC's verdict, exit status and counts.
- The 25 models of tlabench and 66 variants of them agree with TLC. Some variants break a property on purpose.
- In 2,400 random specs of this project's generators and 1,344 of [FuzzTLA](https://github.com/tlaplus/model-checker-hardening) that ran to an end, no verdict was wrong.
- The tests notice all 605 mistakes that were planted in the program on purpose.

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
