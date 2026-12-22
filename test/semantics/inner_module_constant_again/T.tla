---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
CONSTANT P
Q == P
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
