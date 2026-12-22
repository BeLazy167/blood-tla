---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == [i \in {0, 1} |-> x = i \/ x = 0][1]
Next == x' = x
Inv == TRUE
====
