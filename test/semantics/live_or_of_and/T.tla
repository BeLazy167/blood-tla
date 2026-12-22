---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x = 9) \/ (<>(x = 3) /\ <>(x = 8))
Q == <>(x = 9) \/ (<>(x = 3) /\ <>(x = 2))
====
