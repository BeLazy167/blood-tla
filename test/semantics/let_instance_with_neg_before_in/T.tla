---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = (LET I == INSTANCE M WITH Op <- -.
             IN I!Res)
Next == UNCHANGED x
Inv == x = -5
====
