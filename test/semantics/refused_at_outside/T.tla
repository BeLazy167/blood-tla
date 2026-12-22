---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
R == @
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
