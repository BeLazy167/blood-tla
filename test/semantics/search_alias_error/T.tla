---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Inv == x = 0
A == [y |-> 1 \div 0]
====
