---- MODULE T ----
\* Six pieces: a new one goes before, between and behind the others, or is there already.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{}, {0}, {3}, {7}, {0, 8}, {1, 2}, {4, 5, 6}} /\ x = 0
P == 0..8
Next == x < 5 /\ x' = x + 1 /\ \E p \in Z : Z' = (Z \ {p}) \cup {{(q + 3) % 9 : q \in p}}
Inv == Cardinality(Z) > 4
====
