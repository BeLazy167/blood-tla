---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \/ x = 5 /\ x' = 1 \div 0 /\ y' = y
        \/ x < 2 /\ x' = x + 1 /\ y' = y
====
