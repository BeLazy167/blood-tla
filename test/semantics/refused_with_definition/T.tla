---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Sub WITH Pub <- TRUE
Init == x = 0
Next == UNCHANGED x
Inv == I!Pub
====
