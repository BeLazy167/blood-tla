---- MODULE T ----
EXTENDS Integers, Bags
VARIABLE x
I == INSTANCE Part
Mine(a) == 9
Init == x = 0
Next == UNCHANGED x
Inv == I!G = 9
====
