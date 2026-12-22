---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub
Init == x = 0
Next == UNCHANGED x
Inv == I!J!H
====
