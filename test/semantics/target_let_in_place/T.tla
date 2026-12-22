---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == (LET P == x' IN P) = 1
Inv == x = 0
====
