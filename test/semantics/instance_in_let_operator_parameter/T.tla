---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Op(G(_)) == LET I == INSTANCE Part WITH O <- G IN I!P = 4
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == Op(LAMBDA a : a + 1)
====
