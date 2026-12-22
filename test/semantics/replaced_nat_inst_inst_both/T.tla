---- MODULE T ----
EXTENDS TLC
VARIABLE x
INSTANCE Naturals
I == INSTANCE Part
S1 == {1, 2}
S2 == {1, 2, 3}

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<Nat = {1, 2}, Nat = {1, 2, 3}, I!G, I!H>>)
====
