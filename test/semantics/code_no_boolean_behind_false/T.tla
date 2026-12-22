---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x \in 0..1 /\ y \in 0..1
Next == \/ x' = 1 - x /\ y' = y
        \/ x = 1 /\ ((x > 10 /\ y) = FALSE) /\ ((x < 10 \/ y) = TRUE) /\ x' = x /\ y' = 1 - y
====
