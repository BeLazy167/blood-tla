---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Kk(z) == LET RECURSIVE K(_)
              K(p) == IF p = 0 THEN p' ELSE K(p - 1) IN K(z)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
