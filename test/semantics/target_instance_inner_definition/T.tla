---- MODULE T ----
EXTENDS Integers
VARIABLE x
I(p) == INSTANCE Sub WITH v <- p
Init == x = 0
Next == I(x)!A
Inv == x = 0
====
