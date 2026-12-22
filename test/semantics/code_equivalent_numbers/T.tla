---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 2
Next == \/ x < 2 /\ x' = x + 1 /\ y' = y
        \/ x = 2 /\ (x <=> y) /\ x' = 0 /\ y' = 1
====
