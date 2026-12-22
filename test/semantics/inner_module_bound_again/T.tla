---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
Q == \E P \in {1} : TRUE
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
