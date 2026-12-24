---- MODULE T ----
EXTENDS Naturals
VARIABLES x, y
F(a) == INSTANCE M WITH vx <- x, vy <- y, vw <- x * 10 + a
Init == F(1)!I
Next == x' = x /\ y' = y
Inv == y = 2 * (x * 10 + 1)
====
