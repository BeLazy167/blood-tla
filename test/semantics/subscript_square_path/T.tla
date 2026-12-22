---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH v <- x
Init == x = 0
Next == [x' = 1]_(I!vs(1))
Inv == TRUE
====
