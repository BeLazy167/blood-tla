---- MODULE T ----
\* UNION of the pieces that pass, and of those that two differences leave.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 4 /\ x' = x + 1 /\ Z' = {UNION {p \in Z : x \in p}, UNION ((Z \ {{0, 1}}) \ {{2}}), {x, 7}}
====
