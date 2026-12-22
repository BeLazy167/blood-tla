---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Ap(O(_), p) == O(p)
RECURSIVE K(_)
K(p) == IF p = 0 THEN Ap(LAMBDA a : a', p) ELSE K(p - 1)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
