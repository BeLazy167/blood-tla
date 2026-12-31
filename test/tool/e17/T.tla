---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = IF BagIn(1, x) THEN 1 ELSE 2
====
