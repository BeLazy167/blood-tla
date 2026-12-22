---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = UNION {Nat}
Next == UNCHANGED x
Inv == TRUE
====
