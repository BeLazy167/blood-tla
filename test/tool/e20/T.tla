---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = 2 ^ (x - 1)
====
