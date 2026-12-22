---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = x \/ (x = 0 /\ x' = 1)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x = 1)
====
