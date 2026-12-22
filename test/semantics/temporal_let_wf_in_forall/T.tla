---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == \A i \in 0..3 : LET F(A) == WF_x(A /\ x = i) IN F(Next)
====
