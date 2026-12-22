---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_, _)
K(p, O(_)) == IF p = 0 THEN O(p') ELSE K(p - 1, O)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
