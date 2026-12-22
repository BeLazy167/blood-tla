---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET F(Op(_)) == Op(2) IN LET G(p) == []<>(x = p) IN F(G)
====
