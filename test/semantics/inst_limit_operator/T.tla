---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
G(i) == i + x
F == INSTANCE M WITH v <- x, w <- G
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, F!S>>)
====
