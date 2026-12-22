---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
D == LET b == x IN FALSE
Init == x = 0
Next == UNCHANGED x
Inv == D
====
