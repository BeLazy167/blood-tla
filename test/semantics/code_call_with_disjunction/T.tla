---- MODULE T ----
EXTENDS Integers
VARIABLES x
Id(p) == p
Init == x = 0
Next == (\A i \in {1} : Id(TRUE \/ TRUE)) /\ x' = 1 - x
====
