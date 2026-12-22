---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
C == x' > x
Inv == PrintT(x)
====
