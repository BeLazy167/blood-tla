---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ [i \in {1} |-> x' > 0 \/ x' > 0][1]
Inv == x < 2
====
