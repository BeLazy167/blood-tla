---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = x ^ x
====
