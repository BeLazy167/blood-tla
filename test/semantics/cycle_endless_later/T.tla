---- MODULE T ----
EXTENDS Integers
VARIABLE x
RECURSIVE R(_)
R(n) == R(n + 1)
Init == x = 0
Next == x' = 1
Inv == x = 0 \/ R(x) = 0
====
