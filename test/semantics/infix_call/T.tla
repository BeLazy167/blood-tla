---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == +(1, 2) = 3 /\ \cup({1}, {2}) = {1, 2} /\ -.(1) = 0 - 1
====
