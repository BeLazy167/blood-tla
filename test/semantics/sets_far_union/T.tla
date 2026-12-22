---- MODULE T ----
\* UNION of the pieces that pass a test, and of those that two differences leave.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 4 /\ x' = x + 1 /\ Z' = {UNION {p \in Z : Cardinality(p) > 1}, UNION ((Z \ {{0, 11}}) \ {{2}}), {x * 7, 60}, {2}}
====
