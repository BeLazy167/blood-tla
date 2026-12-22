---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
dd == 1
Init == x = 0
Next == UNCHANGED x
Inv == L(dd) :: x = 0
====
