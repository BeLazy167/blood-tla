---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
G(a) == a = x
K(a, Op(_)) == FALSE
Init == x = 0
Next == UNCHANGED x
Inv == K(x, G)
====
