---- MODULE T ----
VARIABLE x
G(a, b) == a
I == INSTANCE Sub WITH F <- G
Init == x = 0
Next == UNCHANGED x
Inv == I!Val = 1
====
