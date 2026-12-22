---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
Inv == x = 0
A == [y |-> CHOOSE n \in {1} : n = x + 5]
====
