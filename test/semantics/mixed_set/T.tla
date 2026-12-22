---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT mv
VARIABLES x, y
Init == x \in {1, "a"} /\ y = 0
Next == x' = x /\ y' = y
====
