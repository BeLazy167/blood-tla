---- MODULE T ----
EXTENDS Integers
VARIABLE x
f == [i \in 0..1 |-> i]
Init == x = 0
Next == x' = x + 1
C == x < 2
V == f[x]
====
