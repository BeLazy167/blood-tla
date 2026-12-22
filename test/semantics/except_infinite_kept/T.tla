---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == LET f == [[n \in Nat |-> n] EXCEPT ![1] = 5] IN f[1] = 5 /\ f[2] = 2
====
