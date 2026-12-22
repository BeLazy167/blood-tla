---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS m, n, k, u
VARIABLE x
Init == x = 0
Next == x < 2 /\ x' = (IF m \in STRING THEN 1 ELSE 2)
Inv == x < 2 \/ PrintT("reached")
====
