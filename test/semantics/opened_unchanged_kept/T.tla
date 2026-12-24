---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Moved == ~(UNCHANGED x)
Init == x = 0 /\ y = 0
Next == x' \in {1, 0} /\ y' = 0 /\ Moved
====
