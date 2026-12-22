---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Is2(p) == p = 2
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET F(Op(_)) == []<>Op(x) IN F(Is2)
====
