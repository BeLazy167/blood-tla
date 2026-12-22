---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x < 2 /\ x' = x + 1
C == x' = 9
Spec == Init /\ [][Next]_x /\ WF_x(C)
P == <>(x = 2)
====
