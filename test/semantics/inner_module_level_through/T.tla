---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == 7
---- MODULE Inner ----
K(p) == p'
Q == K(x')
====

Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
