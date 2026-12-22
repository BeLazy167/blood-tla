---- MODULE T ----
\* The step is long, and there are 64 places it can start from.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {<<0, 0>>, <<3, 5>>, <<7, 7>>} /\ x = 0
Pairs == (0..7) \X (0..7)
Next == x < 3 /\ \E p \in S : x' = x + 1 /\ S' = {q \in Pairs : (q[1] * (p[1] + x) + q[2] * p[2] + x) % 11 = 3 /\ q[1] + p[2] < 9} \cup {p}
====
