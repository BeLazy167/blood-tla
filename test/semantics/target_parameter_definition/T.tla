---- MODULE T ----
EXTENDS Integers
VARIABLE x
P == x'
Set(p) == p = 1
Init == x = 0
Next == Set(P)
Inv == x = 0
====
