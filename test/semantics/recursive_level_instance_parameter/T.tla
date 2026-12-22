---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
J(z) == INSTANCE Part WITH c <- z, v <- x
RECURSIVE K(_)
K(p) == IF p = 0 THEN J(p)!P ELSE K(p - 1)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
