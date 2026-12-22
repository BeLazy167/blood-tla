---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0 /\ ~(\E i \in {0} : i)
Next == UNCHANGED x
Inv == x = 0
====
