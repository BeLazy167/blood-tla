---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
K(a) == FALSE
Init == x = 0
Next == UNCHANGED x
Inv == K(LET b == x IN 1)
====
