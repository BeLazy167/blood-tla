# Checking a recorded run: `blood-tla conform`

`blood-tla conform -trace run.jsonl [-config Spec.cfg] Spec.tla` says whether a logged run of a real program is a behaviour of the
spec. Java TLC has no such command. The options, the format of the log and the exit statuses are those of `everystate conform`
0.4.1. Where its help leaves something open, or its answer is not what its help says, this page decides.

## 1. When a trace conforms

**The spec.** A *state* gives every variable a value. A *step* is a pair of states (s, t) that Next allows. Only bounded behaviours
count: every state satisfies each CONSTRAINT, and every step each ACTION_CONSTRAINT. `-noconstraints` drops both. SYMMETRY, VIEW, ALIAS,
POSTCONDITION and fairness play no part.

**Properties are not checked**, as in everystate, also not those that a finite run can break, such as `[][x' > x]_x`. The output names them:
`Not checked: PROPERTY Up`. With `-json` they are in `notChecked`. Fairness is left out without such a line.

**A step of an action.** Next is opened through `\/`, `/\`, `\E`, `\A`, LET, IF, CASE, `[A]_v`, `<<A>>_v`, the right side of `=>`, the
definitions it uses, and the operators and actions that they get as arguments. (s, t) is a step of A with the arguments v when a use of A
with those arguments, met on that way, makes the step. So one step can have several names: with `Report(i) == \E o \in Final : Settle(i, o)`,
a step of `Settle(1, "ok")` is also one of `Report(1)`, and every step is one of `Next`. With `Do(Op(_), v) == Op(v)`, a step by `Do(Add, 1)` is one
of `Do` and of `Add(1)`.

- A definition is an action where it is used when its body or an argument has a prime there. A name that is an action nowhere is a mistake in the trace (21).
- An action of an instance goes by its name in its own module: `Up`, not `I!Up`, also when the config has `CONSTANT I!Up <- Alt`. Then the step is one
  of `Up`, with the parameters of `Up`, and one of `Alt`.
- `[A]_v`: the step that leaves v as it is does not come from A. `x = 0 => A`: where the left side is false, the step does not come from A.
- **What is not followed.** A use can stand where it is only a value: in the condition of an IF, in a guard of a CASE, on a side of `<=>` or `=`, in a
  set or a function, as in `[k \in S |-> A(k)][i]`, or below two `~`. When such a use takes part in a step that fits the observation, nobody can say here
  whether A made it. Then the check ends with 75 and the place. When no such step fits, the use does not matter.
- Below one `~`, or left of `=>`, a use never makes a step. When every use of the name is one of these, the check ends with 75 as well, because
  the name is one of the spec and the log means something by it that is not defined here. A use inside ENABLED is none.

**The trace** is a list of observations o1 ... on. An entry with none of `action`, `params` and `state` says nothing and is left out, as in
everystate. A program that writes `event` for `action` would see no other sign of it, so the output says how many there are and which keys the
first one has. With `-json` the number is `ignored`. `params` without an action is a mistake in the trace (21). An
observation *fits* a state when every variable in its `state` matches (section 2). It fits a step (s, t) when it fits t and, if
it names an action, (s, t) is a step of that action with those `params`.

**The trace conforms** when there is a finite behaviour s0, s1, ... that begins in an initial state and passes the observations in order:

1. When o1 names no action, it describes a state and not a step: the initial state, or with `-hidden N` a state that at most N steps lead to.
   Rule 3 does not hold for it. When o1 names an action, the initial state was not logged, and o1 is like the others.
2. Before each observation there are at most N steps that nobody logged (`-hidden N`, 0 by default). This holds for o1 too.
3. Then comes exactly one step that fits the observation. This is for o2, o3, ..., and for o1 when it names an action.
4. With `-stutter`, an observation without an action may also be a second look: it fits the state reached by 2, without a step.

A step may leave every variable as it is, but only when Next itself allows that. The stuttering that `[][Next]_v` always allows is
asked for with `-stutter`. Without it, a program that logs the same state twice claims that something happened.

**Params** as an array are all arguments, in order. As an object they are some or all of them, by the names of the parameters. A name
that no action of that name has is a mistake in the trace (21). An array of the wrong length fits no step, and neither does an object with a
parameter that only another action of the same name has.
The parameters of an instance come first: a step of `F(2)!Add(3)` with `F(p) == INSTANCE M` has the params `[2, 3]`.
In an object `p` is 2; when the action has a parameter p of its own, the name means that one. An action that a LET defines has only the parameters that
stand in the LET. That holds inside an instance too: `Put(k)` from a LET in `F(p)!Go` has the params `[k]`, and `p` is none of them.

**Arguments without a value.** TLA+ works an argument out only where the action needs it, so `Act(Head(q))` can make a step while q is empty. The arguments
that the log gives are compared first. When one that has a value does not fit, that use is not worked out at all. One that has none, or that has a prime, waits
until the step comes about and its state fits. Then its error counts (255), unless another argument does not fit. An
argument that the log leaves out is never worked out for this. An operator cannot be compared with JSON: when everything else fits, the check ends with 75. In a
printed action `_` stands for an argument without a value.

**Invariants.** The run violates the invariants when there are behaviours that fit o1 ... oi, and every one of them has a state, logged or
not, that breaks an invariant. The first such i is reported, with status 12, also when a later observation fits nothing. As long as one
fitting behaviour keeps the invariants, the log does not show a violation; then there is only a note. An invariant whose value is no boolean is an error (255),
but as in TLC not behind one that is false in the same state, and not in a state that only behaviours reach that broke one before.

**The limit.** More than N states (`-limit`, 100000) after an observation, or after the unlogged steps before one, end the check without a verdict.

## 2. When a JSON value matches a value of the spec

| JSON | matches |
|---|---|
| `true`, `false` | that boolean |
| a number | the equal integer; `3.0` and `30e-1` are 3 |
| a string | the string, and the model value with that name |
| an array | the sequence with matching elements in this order; the set, when the elements of the array and those of the set can be paired one to one |
| an object | the record or function, when the keys and the arguments can be paired one to one, with matching values |
| an object with the key `"..."` | the same, but arguments may be left over; the value of `"..."` does not matter |
| `null` | nothing |

A key matches a string or a model value with that text, an integer written the usual way (`"3"`, not `"03"`), and any other argument by
the text TLC prints for it (`"TRUE"`, `"<<1,2>>"`). Spaces between its parts do not count. Those inside a string do, so `<<"a b">>` and `<<"ab">>` are
two keys, and none may stand inside a word.

A sequence is a function on 1..n, so `{"1": "a"}` matches `<<"a">>`. `[]` matches `<<>>` and `{}`, and the object without keys matches `<<>>`.
`[0, 0]` does not match `{0}`: a set holds nothing twice. Pairing matters where one JSON value matches several members: `["a", "a"]`
matches a set of the string "a" and the model value a, and two partial records must stand for two members.

## 3. Exit status

0 conforms, 20 does not, 21 trace cannot be read, 22 over the limit, 12 invariant, 10 assumption, 150 parse, 151 config, 255 evaluation
error, 75 unsupported, 1 wrong arguments. When the trace names an action, only that action is worked out, as in a trace spec
written by hand. An error in another action is for the model checker to find. An error on the way to a use of the action counts, such as a CASE
without a true arm. Where a name that `\E` binds is an argument in the log, the members that do not match it are not tried, so an error that only
they give is not found.

## 4. How it is checked

The set of states that the run may be in is kept after each observation. It is a small breadth-first search from the set before it, with
the initial states, steps, constraints and table of states of `search.blood`. A state is kept twice when needed: reached by a behaviour that
keeps the invariants, and by one that does not. The successors of a state are remembered, because unlogged steps come
back to the same states. With a named action, a `\E x \in S` whose x is an argument in the log only tries the members that match it, so the
time does not grow with the number of actors squared.

**Which definitions lead to the action** is found before any state is looked at (`look` in `eval.blood`). For each expression it tells whether a use of the
action in it can make it true, or false, and whether it is an action itself. `way` is the only place that knows which part of which form is followed, denied or a
loose value, and `step_by` goes by it. Definitions can use each other, so `bits` goes round until nothing changes, and only then an answer is kept. The parameters
of a definition stand for what the call gives them. A question that stays open on the way, a loose use or an argument without a value, is kept in `QUESTION`,
and `is_named` in `conform.blood` answers it when the step fits.

## 5. How it can fail

Each line has cases in `test/conform.py`.

| It could | Noticed by |
|---|---|
| lose a candidate: keep one state instead of the set, or drop a state that an earlier observation had | behaviours with parts left out |
| allow more or fewer unlogged steps than N, or none before o1 | N and N + 1 steps left out |
| take a stuttering step without `-stutter`, or for an observation with an action | the same state logged twice |
| use the constraints on some states only | behaviours that touch the bound |
| mix up arguments: order, names, `\E` in another order than the arguments, two uses of one action | params by place and by name |
| skip a member while it looks for the arguments | actions with changed params |
| take the name from the wrong use, or lose the rest of a `/\` around it | guarded, nested and joined actions |
| match values too loosely or too strictly | the table of section 2, both ways |
| call a violation that only some candidates have, or miss one that all behaviours have at different states | invariants on ambiguous traces |
| fail to read a log: escapes, numbers, arrays over many lines, an empty file | files of each kind |
| get slow or wrong in long runs | 600 and 5,000 actors, 5,000 observations |
| turn an error into a verdict | specs that fail while they are worked out |
| lose the name behind a form: a CASE, a LET, `[A]_v`, an operator that was passed on, an action that uses itself | a case for each form, and random trees of them |
| keep an answer that was found while a definition was still being looked at | actions that use each other in a circle |
| say "not possible" or "no action" of a use that it cannot follow | uses as values and below `~` |
| take the params of one action for another one of the same name | two instances and two LETs with one name |
| work out an argument that TLC would not, or forget its error | arguments without a value that are needed, not needed, or settled by another one |
| look into a value as a kind that it is not | every kind of value against every kind of JSON |
| read an operator as a value while it prints | actions with operators as arguments in every message |
| let a VIEW or SYMMETRY of the config put two states together | both in the config |
| lose an invariant behind the 60th | 130 invariants |

## 6. Where everystate 0.4.1 answers differently

`test/conform.py --everystate PROGRAM --tlc 15` finds these. In each case Java TLC, given a spec that goes along the trace, says what we say.

| Case | everystate | here |
|---|---|---|
| An action used behind a condition in Next, as in `x = 0 /\ A(1)`, below another action, by way of IF, or in an instance | Does not know the name (21), or knows only the other uses of it (20) | Every use counts |
| `"action": "Next"` | Means the steps that it has no other name for, so other steps do not match (20) | Every step is one of `Next` |
| Every behaviour that fits breaks an invariant, but not all of them at the same observation | Conforms, with a note (0) | Violated (12) |
| Many arguments: `Kill(g, why, over)` with 296 guests or more, 2 reasons and 56 numbers | Rejects valid runs at some observation (20) | Conforms |

The last one was reported on 2026-12-03 for a run of 600 guests. With 298 guests it comes after 12 kills. The state that everystate prints there
is right, but it calls `Deadline("g0")` possible, whose condition is false in that state, and `Kill("g12", "deadline", 0)` impossible, which is
possible. The same step from the first state is accepted. So it works out conditions wrongly after some steps. The runs with up to 294
guests that we tried conformed. The cause inside everystate is not known.

An error in an action that the trace does not name ends everystate with 255. Here only the named action is worked out, so the check goes on.
