---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
R == 7
I(z) == INSTANCE Aa

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<I(1)!P>>)
====
