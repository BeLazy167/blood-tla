---- MODULE T ----
EXTENDS Integers
VARIABLE x
RECURSIVE R(_)
R(n) == R(n + 1)
Init == x = 0
Next == x' = 1 /\ R(x) = 0
Inv == TRUE
====
