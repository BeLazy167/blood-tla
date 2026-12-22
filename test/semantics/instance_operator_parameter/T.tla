---- MODULE T ----
EXTENDS Integers
VARIABLE x
G(a) == a + 2
I(P(_)) == INSTANCE Sub WITH Op <- P
Init == x = 0
Next == UNCHANGED x
Inv == I(G)!V2 = 7
====
