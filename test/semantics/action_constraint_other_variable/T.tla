---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \/ y < 2 /\ y' = y + 1 /\ x' = x
        \/ x < 2 /\ x' = x + 1 /\ y' = y
C == x' > x
====
