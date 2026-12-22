---- MODULE T ----
\* The members of a set of sets that is worked out make successors in TLC's order, equal ones once.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 2 /\ \E p \in Z \cup {{x, 7}, {2}, {x + 1}, {0, x + 1}} : x' = x + 1 /\ Z' = {p, {8}}
Inv == {1} \notin Z
====
