---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == LET S == x = 0 /\ [][x' = 1]_x IN S
Inv == x \in {0, 1}
====
