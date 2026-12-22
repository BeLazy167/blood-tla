---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G(p, q) == IF p = 1 \/ q = 1 THEN []<>(x = 2) ELSE []<>(x = 7)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == G(1, x)
====
