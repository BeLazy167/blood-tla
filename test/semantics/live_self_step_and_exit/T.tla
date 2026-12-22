---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == UNCHANGED <<x, y>> \/ (x = 0 /\ x' = 1 /\ y' = y)
Spec == Init /\ [][Next]_<<x, y>> /\ WF_<<x, y>>(Next)
P == <>(x = 1)
====
