---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT mv
VARIABLES x, y
Init == x = 2147483647 /\ y = 0
Next == x' = x + 1 /\ y' = y
====
