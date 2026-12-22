---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G2(p) == WF_x(Next /\ x = p)
F(Op(_)) == Op(0) /\ Op(1)
Spec == Init /\ [][Next]_x
Prop == F(G2)
====
