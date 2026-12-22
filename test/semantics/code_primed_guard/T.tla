---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Double == x' * 2
Next == \/ x < 3 /\ x' = x + 1 /\ y' = Double
        \/ x' \in 0..3 /\ Double = y /\ y' = 0
        \/ x' = 0 /\ y' = x' /\ y' = Double
====
