---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS m, n, k, u
VARIABLE x
Init == x = 0
Next == x < 2 /\ x' = Cardinality({m, 1})
Inv == x < 2 \/ PrintT("reached")
====
