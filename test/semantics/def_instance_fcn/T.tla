---- MODULE T ----
VARIABLE x
f[y \in {1}] == INSTANCE Integers
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
