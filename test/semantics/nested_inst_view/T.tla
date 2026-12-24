---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Abs WITH x <- (x % 3)
Init == x = 0
Next == x' = (x + 1) % 6
V == I!ViewVal
====
