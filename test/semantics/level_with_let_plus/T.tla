---- MODULE T ----
EXTENDS Integers
VARIABLE x
F(p) == INSTANCE M WITH c <- p
RECURSIVE R(_)
R(n) == IF n <= 0 THEN 1 ELSE F(n)!K!S + R(n - 1)
Init == x = 0
Next == x' = R(2) % 3
====
