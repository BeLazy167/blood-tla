---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<[i \in 1..3 |-> i], {1, 2}>>) /\ Print(<<1>>, x = 0)
====
