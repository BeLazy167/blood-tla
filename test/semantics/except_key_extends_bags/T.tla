---- MODULE T ----
EXTENDS Integers, Bags
CONSTANT m
VARIABLE x
Init == x = [SetToBag({1, 2}) EXCEPT ![m] = 9]
Next == x' = x
====
