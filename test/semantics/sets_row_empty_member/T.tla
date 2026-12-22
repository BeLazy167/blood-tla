---- MODULE T ----
\* An unused place in the row looks like the empty set, which is a member only at the end.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 3 /\ x' = (IF {} \in Z THEN 3 ELSE x + 1) /\ Z' = IF x = 1 THEN Z \cup {{}} ELSE Z \cup {{x, 6}}
====
