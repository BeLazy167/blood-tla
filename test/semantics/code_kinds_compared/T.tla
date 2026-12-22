---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = "a"
Next == \/ x < 3 /\ x' = x + 1 /\ y' = y
        \/ x = 3 /\ y = 1 /\ x' = 0 /\ y' = y
====
