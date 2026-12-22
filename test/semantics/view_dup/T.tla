---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x = 0 /\ x' = 1 /\ y' \in {0, 7}
V == x
Inv == y # 7
====
