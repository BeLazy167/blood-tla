---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(g(_)) == INSTANCE M WITH v <- x, w <- LAMBDA i : g(i)
G(i) == i + x
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, F(G)!S>>)
====
