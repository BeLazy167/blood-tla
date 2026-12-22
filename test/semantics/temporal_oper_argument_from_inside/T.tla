---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G(p) == []<>(x = p)
B(p) == []<>(x = p + 9)
F(Op(_), n) == Op(n)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == \A i \in 0..3 : F(G, i)
====
