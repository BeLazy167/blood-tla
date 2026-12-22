---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Op(m) == LET F(p) == []<>(x = p + m) IN F(1)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == Op(2)
====
