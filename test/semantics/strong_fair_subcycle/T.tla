---- MODULE T ----
EXTENDS Integers
VARIABLE x
A == x = 3 /\ x' = 4
Next == \/ x = 1 /\ x' = 2
        \/ x = 2 /\ x' \in {1, 3}
        \/ x = 3 /\ x' = 1
        \/ A
        \/ x = 4 /\ x' = 4
Init == x = 1
Spec == Init /\ [][Next]_x /\ WF_x(Next) /\ SF_x(A)
P == <>(x = 4)
====
