---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
A == LET y == x' IN y' = 1
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
