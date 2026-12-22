---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH Op <- SUBSET
Init == x = 0
Next == UNCHANGED x
Inv == I!Val = {{}, {1}}
====
