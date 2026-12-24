---- MODULE T ----
EXTENDS Integers
VARIABLE x
I(q) == INSTANCE Abs WITH x <- (x + q)
Init == x = 0
Next == x < 2 /\ x' = x + 1
Inv == I(10)!Val = (x + 11) + ((x + 12) + 7)
====
