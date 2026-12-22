---- MODULE T ----
EXTENDS Integers
VARIABLE x
CONSTANT K
Init == x = 0
Next == UNCHANGED x
Inv == K = 1
One == 1
Two == 2
G(a) == a
I == INSTANCE Sub
====
