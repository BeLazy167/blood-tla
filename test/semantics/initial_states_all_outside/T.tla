---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x \in {0, 1, 2}
Next == x' = x
C == x > 10
====
