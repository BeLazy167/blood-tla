---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE K(_)
K(p) == LET I == INSTANCE Part WITH c <- 1, v <- p IN IF p = 0 THEN I!P ELSE K(p - 1)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
