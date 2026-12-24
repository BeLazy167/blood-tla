---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(p) == INSTANCE M WITH v <- x, c <- p
G(p) == F(p)!S + 1
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, G(x)>>)
====
