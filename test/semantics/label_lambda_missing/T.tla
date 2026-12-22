---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Op(P(_)) == P(0)
Init == x = 0
Next == UNCHANGED x
Inv == Op(LAMBDA a : L :: a = 0)
====
