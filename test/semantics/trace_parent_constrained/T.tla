---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, y
Init == x \in {0, 1} /\ y = 0
Next == x < 2 /\ x' = 2 /\ y' = y
C == x = 1
Inv == x # 2
====
