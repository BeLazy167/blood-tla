---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(a) == INSTANCE M WITH w <- Print("w", a + 10)
I == INSTANCE M WITH w <- Print(<<"u", x>>, x + 1)
K == F(1)!Use
Init == x = 0 /\ PrintT(K) /\ PrintT(F(2)!Use)
Next == x < 1 /\ x' = x + 1 /\ PrintT(F(x)!Use)
Inv == PrintT(<<"inv", x, F(x)!Use, I!Use, I!G>>)
====
