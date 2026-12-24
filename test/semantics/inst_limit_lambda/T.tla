---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(p) == INSTANCE M WITH v <- x, w <- LAMBDA i : p * i
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, <<F(x)!S, F(1)!S, F(F(1)!At(2))!S>>>>)
====
