---- MODULE T ----
EXTENDS Naturals
VARIABLE x
I(k) == INSTANCE M WITH k <- k
G(n) == n * 10
Init == x = I(5)!F(2)
Next == UNCHANGED x
Inv == x = 20
====
