---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [[n \in Nat |-> 1 \div n] EXCEPT ![0] = 5][0] = 5
====
