---- MODULE T ----
\* Two sets of sets are equal only when each has the members of the other.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 4 /\ x' = (IF Z = {{0, 1}, {2}} \/ {{2}, {0, 1}, {8}} = Z THEN 4 ELSE x + 1) /\ Z' \in {Z \ {{3, 4, 5}}, Z \cup {{x + 6}}}
====
