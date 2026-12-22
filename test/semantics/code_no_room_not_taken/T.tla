---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \/ x < 3 /\ x' = x + 1 /\ y' = y
        \/ x' = x + 1000 /\ y = 5 /\ y' = y
====
