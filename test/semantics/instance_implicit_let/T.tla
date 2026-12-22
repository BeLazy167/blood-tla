---- MODULE T ----
VARIABLE x
Init == x = (LET c == 1  I == INSTANCE M IN I!Val)
Next == UNCHANGED x
====
