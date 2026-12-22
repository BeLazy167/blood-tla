---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Sub WITH c <- 1, c <- 2
Init == x = 0
Next == UNCHANGED x
Inv == I!Pub
====
