---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == IF []<>(x = 2) THEN []<>(x = 1) ELSE []<>(x = 7)
====
