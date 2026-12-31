---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = BagCardinality(<<2147483647, x + 1, 0>>)
====
