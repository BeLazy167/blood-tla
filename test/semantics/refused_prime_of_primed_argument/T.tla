---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Pr(a) == a'
A == Pr(x') = 1
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
