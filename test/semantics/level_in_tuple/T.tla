---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
R == <<[i \in 1..x |-> i]>>
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == DOMAIN R[1] = {1}
====
