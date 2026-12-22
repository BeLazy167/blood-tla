---- MODULE T ----
EXTENDS Naturals
I == INSTANCE M WITH Op <- +
PROPOSITION P1 == 1 = 1
VARIABLE x
Init == x = I!Res
Next == UNCHANGED x
====
