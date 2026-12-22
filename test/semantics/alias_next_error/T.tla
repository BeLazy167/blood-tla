---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 \div (1 - x)
Inv == TRUE
A == [y |-> x + 5]
====
