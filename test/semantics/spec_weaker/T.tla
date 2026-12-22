---- MODULE T ----
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == Init /\ ([][Next]_x \/ WF_x(Next))
Inv == x = 0
====
