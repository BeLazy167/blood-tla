---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH O <- SUBSET
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
