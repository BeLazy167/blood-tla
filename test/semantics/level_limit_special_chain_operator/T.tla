---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
K2(P(_), p) == P(p)
K(P(_), p) == K2(P, p)
Pr(p) == p'
Thing == K(Pr, x')
Inv == TRUE
====
