---- MODULE T ----
EXTENDS A, B
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Override == FALSE
Inv == Good
====
