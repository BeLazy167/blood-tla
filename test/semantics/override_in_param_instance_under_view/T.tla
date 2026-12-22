---- MODULE T ----
EXTENDS Naturals
VARIABLE x
I(n) == INSTANCE M WITH k <- n, a <- x
FullKey == x
V == I(2)!Key
Init == x = 0
Next == x < 3 /\ x' = x + 1
Inv == x < 2
====
