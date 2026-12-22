---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
R == 7
R2 == 6
INSTANCE Bb
I == INSTANCE Bb

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<P, Use, V, I!V, I!P, I!Use>>)
====
