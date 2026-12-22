---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
G(p) == []<>(x = p)
B(p) == []<>(x = p + 9)
A == INSTANCE M
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == A!F(G)
====
