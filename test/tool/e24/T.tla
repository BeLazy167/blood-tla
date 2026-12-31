---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 1
Next == x' = x - 1
Inv == x = 1 \/ 5 \div (x - 1) < 9
====
