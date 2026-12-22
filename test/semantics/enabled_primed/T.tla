---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
E == ENABLED (x = 2 /\ x' = 7)
Init == x = 1
Next == x < 3 /\ x' = x + 1 /\ E'
Inv == x # 2
====
