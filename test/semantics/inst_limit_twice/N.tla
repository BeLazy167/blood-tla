---- MODULE N ----
EXTENDS Naturals
CONSTANT u
VARIABLE x
K(r) == INSTANCE M WITH v <- x, c <- r
Z == K(u)!S
====
