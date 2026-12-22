---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
I == INSTANCE Part WITH O <- ENABLED
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
