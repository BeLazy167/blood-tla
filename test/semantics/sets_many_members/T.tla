---- MODULE T ----
\* The set is too large for a copy of the step for each member, so the step stands in a loop.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {<<0, 0>>, <<1, 0>>} /\ x = 0
Pairs == (0..5) \X (0..5)
Near(p) == {q \in Pairs : q[1] + q[2] = p[1] + p[2] + 1 /\ q[1] >= p[1] /\ q[2] >= p[2]}
Next == \E p \in S : x < 7 /\ x' = x + 1 /\ S' = (S \ {p}) \cup {q \in Near(p) : q \notin S /\ (q[1] + x) % 2 = 0}
====
