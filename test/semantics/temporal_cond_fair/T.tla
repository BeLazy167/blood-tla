---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ (IF TRUE \/ x = 1 THEN WF_x(Next) ELSE TRUE)
Prop == []<>(x = 2)
====
