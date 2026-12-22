---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G(p) == []<>(x = p)
B(p) == []<>(x = p + 9)
F(Op(_)) == x = 0 => \A m \in 0..3 : Op(m)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(G)
====
