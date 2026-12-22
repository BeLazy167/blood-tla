---- MODULE T ----
\* The CHOOSE would fail for an empty set, which is what an unused place in the row looks like.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 3 /\ x' = x + 1 /\ Z' = {{r, 8} : r \in {CHOOSE r \in p : TRUE : p \in Z}} \cup {{x + 4}}
====
