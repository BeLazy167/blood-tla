---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_, _)
K(p, q) == IF p = 0 THEN q' ELSE K(p - 1, q)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
