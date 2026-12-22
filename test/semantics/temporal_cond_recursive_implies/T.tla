---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
RECURSIVE F(_)
F(n) == IF (n = 0 => FALSE) /\ (n > 0 \/ x = 0) THEN F(n - 1) ELSE []<>(x = 2)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(3)
====
