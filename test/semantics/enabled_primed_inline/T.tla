---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == x < 3 /\ x' = x + 1 /\ (ENABLED (x < 3 /\ x' = 7))'
Inv == x # 3
====
