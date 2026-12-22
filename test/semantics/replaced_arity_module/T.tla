---- MODULE T ----
EXTENDS Naturals, TLC, Aa
VARIABLE x
R1(a) == 7

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<Use>>)
====
