---- MODULE T ----
EXTENDS Integers
VARIABLE x
I(K) == INSTANCE Sub WITH N <- K, v <- x
Init == I(0)!Init
Next == I(1)!Next
Inv == x = 0
====
