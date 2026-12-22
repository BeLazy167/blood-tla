---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
Inv == x < 3
A == [y |-> 10 \div (2 - x')]
====
