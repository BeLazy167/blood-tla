---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == \A i \in 0..69 : (i = 66 /\ x = 1) ~> (x = 2)
====
