---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT mv
VARIABLES x, y
Init == x \in {1} /\ y = "a"
Next == y = x /\ x' = 2 /\ y' = y
====
