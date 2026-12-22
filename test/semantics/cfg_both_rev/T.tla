---- MODULE T ----
EXTENDS Integers
CONSTANT N
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Two == 2
Inv == N \in {1, 2}
====
