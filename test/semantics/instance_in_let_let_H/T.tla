---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == LET b == 1 I == INSTANCE Part WITH v <- x, c <- b IN I!H(LAMBDA k : k + x) = x + 1
====
