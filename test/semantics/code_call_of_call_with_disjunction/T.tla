---- MODULE T ----
EXTENDS Integers
VARIABLES x
Id(p) == p
Two(p, q) == p /\ q
Init == x = 0
Next == (\A i \in {1, 2} : Two(Id(TRUE), Id(i > 0 \/ i = 1))) /\ x' = 1 - x
====
