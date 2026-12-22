---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 \div 0
Inv == TRUE
A == [y |-> 1 \div 0]
====
