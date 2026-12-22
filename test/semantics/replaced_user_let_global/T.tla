---- MODULE T ----
EXTENDS Naturals, TLC, Aa, Bb
VARIABLE x
R == 7
R2 == 6

Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<LET K == INSTANCE Aa IN <<K!P, K!Use>>, P>>)
====
