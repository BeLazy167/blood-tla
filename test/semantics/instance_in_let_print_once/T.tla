---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1}
Next == UNCHANGED x
Inv == LET I == INSTANCE Part WITH v <- x IN I!D = 1 /\ I!D = 1
====
