---- MODULE T ----
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == \exists i \in {0} : \forall j \in {0} : i = j
====
