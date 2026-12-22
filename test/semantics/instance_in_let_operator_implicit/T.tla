---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Op(O(_)) == LET I == INSTANCE Part IN I!P = 4
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == Op(LAMBDA a : a + 1)
====
