---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
---- MODULE Inner ----
Oa == x
====
I(q) == INSTANCE Inner
g == I(x)!Oa
RECURSIVE R(_), Q(_)
R(n) == IF n = 0 THEN g ELSE Q(n - 1)
Q(n) == IF n = 0 THEN 1 ELSE R(n - 1)
Init == x = 0
Next == x' = (R(2) + 1) % 3
====
