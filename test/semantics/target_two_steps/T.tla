---- MODULE T ----
EXTENDS Integers
VARIABLE x
P == x'
Q == P
Init == x = 0
Next == Q = 1
Inv == x = 0
====
