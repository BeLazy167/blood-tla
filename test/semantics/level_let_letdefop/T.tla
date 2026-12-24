---- MODULE T ----
EXTENDS Integers
VARIABLE x
F(p) == INSTANCE M WITH c <- p
O(m) == F(m)!S + 1
RECURSIVE R(_)
R(n) == IF n <= 0 THEN 1 ELSE O(n - 1) + R(n - 1)
Init == x = 0
Next == x' = R(2) % 3
====
