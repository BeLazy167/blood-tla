---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0 /\ (x = 0 \/ x = 0)
Next == x' = 1 /\ y' = 0
====
