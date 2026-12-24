---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Abs WITH x <- (x % 4)
Init == x = 0
Next == x < 3 /\ x' = x + 1
C == I!StateOk
====
