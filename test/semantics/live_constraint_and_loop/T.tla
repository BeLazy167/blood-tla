---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1 \/ (x = 2 /\ x' = 0)
Small == x < 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x = 3)
====
