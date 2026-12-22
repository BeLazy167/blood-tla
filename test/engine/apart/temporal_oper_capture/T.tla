---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
F(Op(_), n) == Op(n)
H(n) == LET K(q) == []<>(x = n + q) IN F(K, 0)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == H(2)
====
