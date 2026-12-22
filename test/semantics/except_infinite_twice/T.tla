---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [[n \in Nat |-> n] EXCEPT ![1] = 5, ![1] = @ + 1][1] = 6
====
