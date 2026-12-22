---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == /\ x < 4
        /\ (x < 2 \/ x < 3 \/ x = 9)
        /\ x' = x + 1
        /\ (y = 0 \/ y = 0)
        /\ y' = y
        /\ (x' = 1 \/ x' > 0 \/ y' = 0)
        /\ \E i \in 0..3 : i <= x'
====
