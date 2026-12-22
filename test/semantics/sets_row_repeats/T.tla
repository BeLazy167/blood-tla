---- MODULE T ----
\* Two pieces become equal, so the set has one member less.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 4 /\ x' = x + 1 /\ Z' = {{q \div 2 : q \in p} : p \in Z}
Inv == Cardinality(Z) > 1
====
