---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == LET n == 0 IN x = n /\ [][x' = n + 1]_x
Inv == x \in {0, 1}
====
