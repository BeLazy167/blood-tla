---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Sub WITH zz <- 1
Init == x = 0
Next == UNCHANGED x
Inv == I!Pub
====
