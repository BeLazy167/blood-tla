---- MODULE T ----
EXTENDS TLC, Part
VARIABLE x
INSTANCE Naturals
S1 == {1, 2}
S2 == {1, 2, 3}

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<Nat = {1, 2}, Nat = {1, 2, 3}, G, H>>)
====
