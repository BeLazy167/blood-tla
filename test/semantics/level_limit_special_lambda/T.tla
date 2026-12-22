---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
K(P(_)) == P(x')
Thing == K(LAMBDA p : p')
Inv == TRUE
====
