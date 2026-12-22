---- MODULE T ----
\* The next value is one of several sets of sets, two of which are equal.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 3 /\ x' = x + 1 /\ Z' \in {(Z \ {p}) \cup {{(q + 1) % 9 : q \in p}} : p \in Z}
====
