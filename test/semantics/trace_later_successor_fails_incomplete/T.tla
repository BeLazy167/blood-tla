---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == TRUE /\ ((x' = x + 1 /\ y' = 0) \/ (x = 1 /\ x' = 5))
Inv == x < 2
====
