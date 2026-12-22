---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y \in 0..3
Next == \/ x < 3 /\ x' = x + 1 /\ y' = y
        \/ x = 3 /\ 6 \div y > 0 /\ y = 1 /\ x' = 0 /\ y' = 1
====
