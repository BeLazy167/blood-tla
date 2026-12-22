---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Thing == UNCHANGED ([](x = 0))
Inv == TRUE
====
