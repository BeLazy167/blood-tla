---- MODULE T ----
EXTENDS Integers
VARIABLE x
Op == 2
I == INSTANCE Sub
Init == x = 0
Next == UNCHANGED x
Inv == I!V2 = 7
====
