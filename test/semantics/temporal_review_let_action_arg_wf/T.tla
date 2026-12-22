---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ (LET Fair(A) == WF_x(A) IN Fair(Next))
Prop == <>(x = 1)
====
