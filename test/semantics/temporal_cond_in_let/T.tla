---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET k == 1 IN IF k = 1 \/ x = 0 THEN []<>(x = 2) ELSE []<>(x = 7)
====
