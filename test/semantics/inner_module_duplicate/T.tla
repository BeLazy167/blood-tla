---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
Q == 1
Q == 2
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
