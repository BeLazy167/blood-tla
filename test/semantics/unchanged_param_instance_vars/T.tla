---- MODULE T ----
EXTENDS Naturals
VARIABLES x, y
I(k) == INSTANCE M WITH c <- k, a <- x, b <- y
Init == I(1)!Init
Next == I(1)!Next
====
