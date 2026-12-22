---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET RECURSIVE F(_) F(n) == IF n = 0 THEN []<>(x = 2) ELSE F(n - 1) IN F(3)
====
