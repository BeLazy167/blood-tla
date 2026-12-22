---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
H(p) == p'
RECURSIVE K(_)
K(p) == IF p = 0 THEN H(p) ELSE K(p - 1)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
