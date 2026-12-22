---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in 0..3
Next == x' = (x + 1) % 6
C == x # 2 /\ x < 5
====
