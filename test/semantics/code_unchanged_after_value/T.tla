---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \/ x' \in 0..2 /\ UNCHANGED x /\ y' = (y + 1) % 3
        \/ x' = (x + 1) % 3 /\ y' = 0
        \/ x' \in 0..2 /\ x' = 2 - x /\ y' = 2
====
