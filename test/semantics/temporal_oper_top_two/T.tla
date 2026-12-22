---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G(p) == []<>(x = p)
B(p) == []<>(x = p + 9)
F(Op(_), Q(_)) == Op(2) /\ ~Q(1)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(G, B)
====
