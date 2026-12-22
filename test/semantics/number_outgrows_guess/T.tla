---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 250 /\ y = 0
Next == x < 70000 /\ x' = x + 23250 /\ y' = y
====
