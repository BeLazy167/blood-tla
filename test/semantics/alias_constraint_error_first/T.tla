---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
C == x = 0 \/ 1 \div 0 = 1
Inv == TRUE
A == [y |-> x + 5]
====
