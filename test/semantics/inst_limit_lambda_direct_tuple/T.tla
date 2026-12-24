---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
F == INSTANCE M WITH v <- x, w <- LAMBDA i : <<x, i>>
Init == x = 0
Next == x < 3 /\ x' = x + 1
I == PrintT(<<x, F!S>>)
====
