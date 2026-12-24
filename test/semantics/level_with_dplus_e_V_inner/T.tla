---- MODULE T ----
EXTENDS Integers
VARIABLE x
F(p) == INSTANCE M WITH c <- p, v <- x
Init == x = 0
Next == x' = F(x)!Z % 3
====
