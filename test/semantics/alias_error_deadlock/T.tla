---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x = 0 /\ x' = 1
Inv == TRUE
A == [y |-> 1 \div 0]
====
