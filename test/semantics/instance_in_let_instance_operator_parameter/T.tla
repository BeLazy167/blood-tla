---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(G(_)) == INSTANCE Part WITH O <- G
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == I(LAMBDA a : a + 1)!P = 4
====
