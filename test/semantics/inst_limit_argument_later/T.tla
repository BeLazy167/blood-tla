---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(p) == INSTANCE M WITH v <- x, c <- p
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, <<F(x)!Q, F(1)!S, F(x)!Q>>>>)
====
