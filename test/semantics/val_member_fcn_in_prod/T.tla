---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == ~([i \in {1, 3} |-> i] \in ({1} \X {2}))
====
