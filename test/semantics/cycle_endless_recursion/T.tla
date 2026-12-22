---- MODULE T ----
EXTENDS Integers
VARIABLE x
RECURSIVE R(_)
R(n) == R(n + 1)
Init == x = 0
Next == UNCHANGED x
Inv == R(x) = 0
====
