---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = {1} /\ y = 0
Next == y = 0 /\ x' = x \cup {"a"} /\ y' = 1
====
