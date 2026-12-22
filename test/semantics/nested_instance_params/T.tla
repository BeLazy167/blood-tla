---- MODULE T ----
EXTENDS Integers
VARIABLE x
J(K) == INSTANCE B WITH N <- K
Init == x = 0
Next == UNCHANGED x
Inv == J(2)!I(3)!Val = 5 + x
====
