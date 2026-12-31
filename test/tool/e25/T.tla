---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
Init == x = 0
Next == x' = x + 1
C == 5 \div (0 - 1 - x) < 9
====
