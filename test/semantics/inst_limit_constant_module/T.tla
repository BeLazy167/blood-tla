---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(p) == INSTANCE M WITH c <- p
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, F(x)!S>>)
====
