---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x \in {1, 7, 50000} /\ y = 0
Next == \/ y < 2 /\ x < 40000 /\ x * x > 0 /\ y' = y + 1 /\ x' = x
        \/ y = 0 /\ x * x > 100 /\ y' = 5 /\ x' = x
====
