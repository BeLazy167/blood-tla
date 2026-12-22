---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT cc
Init == x = 0
Next == UNCHANGED x
Inv == L(cc) :: x = 0
====
