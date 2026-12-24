---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F(p) == INSTANCE M WITH v <- x, c <- p
H(q) == INSTANCE N WITH u <- q
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, H(x)!Z>>)
====
