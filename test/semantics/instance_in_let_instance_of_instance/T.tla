---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == LET a == 1 I == INSTANCE Mid WITH k <- a IN I!J!P = x + 2
====
