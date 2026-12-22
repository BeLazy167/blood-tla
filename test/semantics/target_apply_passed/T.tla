---- MODULE T ----
EXTENDS Integers
VARIABLE x
Ap(f) == f[1]
Init == x = 0
Next == Ap([i \in {0, 1} |-> x' = i])
Inv == x = 0
====
