---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
P == 1
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
