---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
F(Op(_)) == \A m \in {0} : Op(m)
H(n) == LET K(m) == []<>(x = n + m) IN F(K)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == H(2)
====
