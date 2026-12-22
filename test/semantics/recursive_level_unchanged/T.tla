---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_)
K(p) == UNCHANGED p \/ K(p)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
