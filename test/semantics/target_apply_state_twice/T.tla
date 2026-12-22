---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == [i \in {0, 1} |-> x = 0 \/ x < 5][1] /\ x' = 0
Inv == TRUE
====
