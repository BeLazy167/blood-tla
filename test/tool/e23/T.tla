---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 5 \div (0 - 2)
Next == x' = x
====
