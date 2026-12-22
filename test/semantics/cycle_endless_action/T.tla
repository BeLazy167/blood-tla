---- MODULE T ----
EXTENDS Integers
VARIABLE x
RECURSIVE R(_)
R(n) == R(n + 1)
Init == x = 0
Next == R(x)
Inv == TRUE
====
