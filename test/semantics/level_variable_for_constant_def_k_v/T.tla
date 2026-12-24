---- MODULE T ----
EXTENDS Integers
VARIABLES x
K0 == 2
F(p) == INSTANCE M WITH v <- x, k <- 2, c <- K0
Init == x = 0
Next == x' = F(1)!K!S % 3
====
