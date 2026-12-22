---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_)
K(p) == IF TRUE THEN p' ELSE K(p)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
