---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I(G(_), k) == INSTANCE Part WITH O <- G, c <- k
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == I(LAMBDA a : a + 1, 5)!Q(1) = 10
====
