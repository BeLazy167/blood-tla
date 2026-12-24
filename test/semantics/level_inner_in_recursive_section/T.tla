---- MODULE T ----
EXTENDS Naturals
VARIABLE x
RECURSIVE R(_)
---- MODULE Inner ----
H == 1
====
R(n) == IF n = 0 THEN x' ELSE R(n - 1)
Init == x = 0
Next == x' = x
====
