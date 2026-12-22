---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == LET dbl(a) == 2 * a I == INSTANCE Part WITH O <- dbl IN I!P = 6
====
