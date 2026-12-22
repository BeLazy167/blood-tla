#!/usr/bin/env python3
"""Project the 25-model score from the models measured so far, and give the stage decision.

usage: projection.py MODEL=RATIO ... STORED_SLOW=RATIO

RATIO is TLC's median time over our median time, same machine. STORED_SLOW is MCLamportMutex with its queues
kept as stored values: TLC's median time over our upper quartile, because a limit must hold for the slower runs
too. It is not part of the score, but below 30, the speed of tlac with that layout, it blocks "go".

budget    what each model must reach for a geometric mean of 100
estimate  Gemini's realistic time for each model, without set search, taken as it is
A group's shortfall is the geometric mean of min(1, measured/budget) over its measured models. It lowers
the unmeasured models of that group. A fast model never raises another one or hides a slow one.
There is no decision until every stage 2 model is measured.
"""
import math, os, sys

STAGE2 = 'DieHard Commit SlushSmall SlidingPuzzles MCLamportMutex CoffeeCan1000 Philosophers7'.split()

rows = [l.split() for l in open(os.path.join(os.path.dirname(__file__), '../docs/budget.txt')) if l[0] != '#']
group = {m: g for m, g, _, _ in rows}
budget = {m: float(b) for m, _, b, _ in rows}
estimate = {m: float(e) for m, _, _, e in rows}
got = {m: float(r) for m, r in (a.split('=') for a in sys.argv[1:])}
if bad := [m for m, r in got.items() if not 0 < r < math.inf]:
    sys.exit(f'not a ratio above zero: {bad}')
stored = got.pop('STORED_SLOW', None)
unknown = set(got) - set(budget)
if unknown:
    sys.exit(f'not a benchmark model: {sorted(unknown)}')

gmean = lambda xs: math.exp(sum(map(math.log, xs)) / len(xs))
short = {}
for g in dict.fromkeys(group.values()):
    seen = [min(1.0, got[m] / budget[m]) for m in got if group[m] == g]
    short[g] = gmean(seen) if seen else None

expected = gmean([got.get(m, budget[m] * (short[group[m]] or 1.0)) for m in budget])
upper = gmean([got.get(m, estimate[m]) for m in budget])
rest = [m for m in budget if m not in got]
for g, s in short.items():
    print(f'{g:8s} shortfall {"not measured" if s is None else f"{s:.2f}"}')
print(f'expected {expected:.2f}x   with the estimates {upper:.2f}x')
if rest:
    need = math.exp((25 * math.log(100) - sum(math.log(r) for r in got.values())) / len(rest))
    print(f'the {len(rest)} models not measured must average {need:.0f}x (budget {gmean([budget[m] for m in rest]):.0f}x)')
missing = [m for m in STAGE2 if m not in got] + (['STORED_SLOW'] if stored is None else [])
if missing:
    decision = 'incomplete, no measurement for ' + ', '.join(missing)
elif max(expected, upper) < 100:
    decision = 'stop'
elif expected >= 100 and stored >= 30:
    decision = 'go'
else:
    decision = 'ask the user' + (f', stored values reach {stored:.1f}x of 30x' if stored < 30 else '')
print('decision:', decision)
