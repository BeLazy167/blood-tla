---- MODULE T ----
EXTENDS Integers
VARIABLE x
G(a) == a
I == INSTANCE Sub WITH c <- G
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
