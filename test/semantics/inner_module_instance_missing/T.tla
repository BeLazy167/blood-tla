---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
I == INSTANCE Other
Q == I!P
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
