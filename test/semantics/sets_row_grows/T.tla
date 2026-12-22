---- MODULE T ----
\* The set gets more members than its shape has room for, and the search starts again.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 6 /\ x' = x + 1 /\ Z' = Z \cup {{x, x + 1}, {x, x + 2}}
====
