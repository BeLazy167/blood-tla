---- MODULE T ----
EXTENDS Naturals, TLC, Aa
VARIABLE x
R == 7
R2 == 6
I == INSTANCE Bb

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<P, Use, I!V>>)
====
