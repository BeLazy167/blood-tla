---- MODULE T ----
EXTENDS Integers
VARIABLES x
Id(p) == p
Two(p, q) == p /\ q
Init == x = 0
Next == (\A i \in {1} : Id(\E j \in {1, 2} : j >= i)) /\ x' = 1 - x
====
