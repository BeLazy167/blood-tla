---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_)
K(p) == p'
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
