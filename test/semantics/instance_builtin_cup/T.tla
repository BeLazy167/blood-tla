---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Sub WITH Op <- \cup
Init == x = 0
Next == UNCHANGED x
Inv == I!Val = {1, 2}
====
