---- MODULE T ----
EXTENDS Integers
VARIABLE x
A == INSTANCE Abs WITH a <- 0, n <- x
Init == x = 0
Next == x' = 1 - x
Inv == ~A!Can
====
