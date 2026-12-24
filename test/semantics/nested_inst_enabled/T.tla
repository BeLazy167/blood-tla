---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Abs WITH x <- (x % 2)
Init == x = 0
Next == x' = (x + 1) % 3
Inv == I!En1 \/ I!En2
====
