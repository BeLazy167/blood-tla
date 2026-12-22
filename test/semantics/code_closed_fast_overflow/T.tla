---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == \E k \in {2147483647} : k + 1 > 0 /\ x' = 1
====
