---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x < 5 /\ x' = x + 1 /\ y' \in {y, y + 10}
V == x
Inv == x # 4
====
