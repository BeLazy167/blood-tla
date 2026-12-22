---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET k == x IN IF k = 0 \/ TRUE THEN []<>(x = 2) ELSE []<>(x = 7)
====
