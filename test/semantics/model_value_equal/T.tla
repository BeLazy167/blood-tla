---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT mv
VARIABLES x, y
Init == x = mv /\ y = 0
Next == x = 1 /\ x' = 2 /\ y' = y
====
