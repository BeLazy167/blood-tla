---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = (LET RECURSIVE F(_)
                 F(a, b) == a + b
             IN F(1, 2))
Next == UNCHANGED x
====
