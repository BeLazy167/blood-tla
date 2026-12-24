---- MODULE T ----
EXTENDS Naturals
VARIABLE x
F(p) == INSTANCE M WITH w <- <<x + p, 7>>, x <- x
Init == x = 0
Next == F(1)!Step(1)
Inv == x < 2
====
