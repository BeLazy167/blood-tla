---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G2(p) == [](x = p)
F(Op(_)) == Op(0)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(G2)
====
