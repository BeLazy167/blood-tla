---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G2(p, q) == (x = p) ~> (x = q)
F(Op(_, _)) == Op(1, 2)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(G2)
====
