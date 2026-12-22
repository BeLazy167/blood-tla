---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
F(Op(_), n) == LET m == n IN Op(m)
H(n) == LET k == n K(m) == []<>(x = k + m) IN F(K, 0)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == H(2)
====
