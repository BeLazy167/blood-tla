---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_)
K(p) == [TRUE]_p \/ K(p)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
