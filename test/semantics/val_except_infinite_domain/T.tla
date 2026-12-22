---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == [[i \in Nat |-> i] EXCEPT ![1] = 10][1] = 10
====
