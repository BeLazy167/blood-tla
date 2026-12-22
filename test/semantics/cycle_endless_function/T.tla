---- MODULE T ----
EXTENDS Integers
VARIABLE x
F[n \in Nat] == F[n + 1]
Init == x = 0
Next == UNCHANGED x
Inv == F[x] = 0
====
