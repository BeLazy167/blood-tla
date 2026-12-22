---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \/ TRUE /\ x < 3 /\ (FALSE \/ y < 2) /\ x' = x + 1 /\ y' = y
        \/ (TRUE \/ x = 1) /\ x > 1 /\ y' = 1 /\ x' = x
        \/ FALSE
====
