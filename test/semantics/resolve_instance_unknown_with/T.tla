---- MODULE T ----
VARIABLE x
I == INSTANCE Sub WITH NoSuch <- 1
Init == x = 0
Next == UNCHANGED x
Inv == I!Val = 1
====
