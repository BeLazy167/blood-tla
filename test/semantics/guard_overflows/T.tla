---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 50000 /\ y = 0
Next == x * x > 100 /\ x' = 1 /\ y' = y
====
