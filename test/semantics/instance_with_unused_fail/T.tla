---- MODULE T ----
EXTENDS Integers
VARIABLE x
F(a) == INSTANCE M WITH bad <- 1 \div 0, ok <- a + 1
Init == x = F(1)!Ok
Next == x' = x
====
