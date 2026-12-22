---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH F <- LAMBDA a : a + 10
Init == x = I!Val
Next == UNCHANGED x
Inv == x = 15
====
