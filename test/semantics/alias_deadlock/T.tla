---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 1 /\ x' = x + 1
Inv == TRUE
A == [y |-> x + 5]
====
