---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 1 /\ y = 0
Next == \/ x < 1000000000 /\ x' = x * 10 /\ y' = y
        \/ x < 40000 /\ x * x > 100 /\ y' = 1 /\ x' = x
====
