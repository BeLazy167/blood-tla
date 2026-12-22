---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Op(a) == L(a) :: a
Init == x = 0
Next == UNCHANGED x
Inv == Op(TRUE)
====
