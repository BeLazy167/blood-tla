---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
K(Op(_)) == FALSE
Init == x = 0
Next == UNCHANGED x
Inv == K(LAMBDA a : a = x)
====
