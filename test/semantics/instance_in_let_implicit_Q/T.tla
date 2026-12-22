---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == LET c == 1 I == INSTANCE Part WITH v <- x IN I!Q(2) = x + 3
====
