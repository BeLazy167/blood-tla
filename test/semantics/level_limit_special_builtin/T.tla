---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
K(P(_, _)) == P([]TRUE, 1)
Thing == K(=)
Inv == TRUE
====
