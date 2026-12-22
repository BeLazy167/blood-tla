---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
R1(a) == 7
I == INSTANCE Aa

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<1>>)
====
