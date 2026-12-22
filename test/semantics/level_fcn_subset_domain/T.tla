---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [s \in SUBSET (1..x) |-> s]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == {2} \notin DOMAIN F
====
