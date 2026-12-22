---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in 1..3 /\ LET E == ENABLED (x = 2 /\ x' = 5) IN E /\ E
Next == x < 3 /\ x' = x + 1
Inv == x # 3
====
