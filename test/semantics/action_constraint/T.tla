---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' \in 0..3 /\ y' \in 0..3
A == x' >= x /\ y' + x' < 5
====
