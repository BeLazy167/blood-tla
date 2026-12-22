---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
f[n \in {0}] == L :: n
Init == x = 0
Next == UNCHANGED x
Inv == f[0] = 0
====
