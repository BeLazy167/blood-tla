---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = 1 - x
P == <>(5 \div (0 - 1 - x) = 9)
====
