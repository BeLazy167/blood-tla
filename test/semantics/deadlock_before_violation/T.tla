---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x \in {0, 1} /\ y = 0
Next == x = 1 /\ x' = 2 /\ y' = y
Inv == x # 2
====
