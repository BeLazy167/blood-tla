---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x /\ ~(\A i \in {0} : i)
Inv == x = 0
====
