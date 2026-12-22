---- MODULE T ----
EXTENDS Integers
VARIABLE x
P == x'
Init == x = 0
Next == UNCHANGED x
Inv == ENABLED (P = 1)
====
