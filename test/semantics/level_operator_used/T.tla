---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
G(a) == a = x
K(Op(_)) == Op(0)
Init == x = 0
Next == UNCHANGED x
Inv == K(G)
====
