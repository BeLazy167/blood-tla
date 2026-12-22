---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET F(p) == p + 1 IN LET G(q) == []<>(x = q) IN G(F(F(0)))
====
