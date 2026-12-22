---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
RECURSIVE F(_)
F(n) == IF n > 0 => x = 9 THEN []<>(x = 2) ELSE []<>(x = 3)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(3)
====
