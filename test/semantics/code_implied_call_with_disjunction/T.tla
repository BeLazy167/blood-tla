---- MODULE T ----
EXTENDS Integers
VARIABLES x
Id(p) == p
Two(p, q) == p /\ q
Init == x = 0
Next == (\A i \in {1, 2} : IF i = 1 THEN i = 1 => Id(x = 0 \/ x < 2) ELSE TRUE) /\ x' = 1 - x
====
