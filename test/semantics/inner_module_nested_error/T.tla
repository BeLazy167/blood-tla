---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
---- MODULE Deep ----
Q == zz
====
R == 1
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
