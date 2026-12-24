---- MODULE T ----
EXTENDS Integers
VARIABLE r
Init == r = [a |-> 1, b |-> 2]
Next == r' = [r EXCEPT !.a = 2, ![1] = 3]
====
