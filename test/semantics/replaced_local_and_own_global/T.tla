---- MODULE T ----
EXTENDS Naturals, TLC, Aa
VARIABLE x
R == 7
Q == 3

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<UseQ, Q>>)
====
