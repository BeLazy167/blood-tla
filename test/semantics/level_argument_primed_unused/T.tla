---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
K(a) == TRUE
Init == x = 0
Next == UNCHANGED x
Inv == K(x')
====
