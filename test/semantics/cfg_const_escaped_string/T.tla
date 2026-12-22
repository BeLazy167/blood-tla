---- MODULE T ----
CONSTANT S
VARIABLE x
Init == x = S
Next == UNCHANGED x
Inv == x = "a\nb"
====
