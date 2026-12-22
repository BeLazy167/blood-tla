---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G(p) == []<>(x = p)
B(p) == []<>(x = p + 9)
F(Op(_)) == Op(2)
H(Op(_)) == F(Op)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == H(G)
====
