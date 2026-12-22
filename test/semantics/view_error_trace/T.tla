---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
V == 1 \div (1-x)
Inv == x = 0
====
