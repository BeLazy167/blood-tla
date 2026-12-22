---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
Inv == x = 0 \/ 1 \div 0 = 1
A == [y |-> 1 \div 0]
====
