---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_)
H(p) == p'
K(p) == IF p = 0 THEN 1 ELSE H(p) + K(p - 1)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
