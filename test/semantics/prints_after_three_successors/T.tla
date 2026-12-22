---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Init == x = 0
Next == (x = 0 /\ (x' \in {1, 2, 3} \/ (PrintT("fourth") /\ x' = 4))) \/ (x > 0 /\ x' = x)
====
