---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 0
G(f(_)) == f(1) + 1
RECURSIVE R(_)
R(h) == IF h = 0 THEN <>(x = 1) ELSE G(LAMBDA k : R(1)) = 2
====
