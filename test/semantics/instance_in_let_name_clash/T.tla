---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == LET v == 1 I == INSTANCE Part WITH v <- x, c <- v IN I!P = x + 1
====
