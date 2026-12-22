---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x \in {1, 2}
Next == x' = 3
Inv == TRUE
C == x > 5
====
