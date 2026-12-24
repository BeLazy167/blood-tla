---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
RECURSIVE R(_)
A(z) == (R(z))'
R(n) == IF n = 0 THEN x' = 1 ELSE R(n - 1)
Init == x = 0
Next == x' = x
====
