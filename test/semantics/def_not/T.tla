---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
~ a == 5
Inv == ~ TRUE = 5
====
