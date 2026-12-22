---- MODULE T ----
EXTENDS Integers
VARIABLES x, b
Init == x = 0 /\ b = FALSE
Next == \/ x < 2 /\ x' = x + 1 /\ b' = ~b
        \/ x = 2 /\ (x <=> b) /\ x' = 3 /\ b' = b
====
