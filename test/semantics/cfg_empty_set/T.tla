---- MODULE T ----
CONSTANT S
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == x \notin S
====
