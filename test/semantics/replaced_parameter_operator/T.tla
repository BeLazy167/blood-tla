---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Mine(a) == 9
I(z) == INSTANCE Aa

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<I(1)!Op(2)>>)
====
