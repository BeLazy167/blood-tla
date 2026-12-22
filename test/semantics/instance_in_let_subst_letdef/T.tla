---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = (LET a == 1
                 I == INSTANCE M WITH c <- a
             IN I!Val)
Next == UNCHANGED x
====
