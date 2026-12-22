---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ (LET F(A) == WF_x(A) IN F(Next))
Prop == TRUE ~> (x = 2)
====
