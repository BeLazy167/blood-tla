---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
S(p) == p = 0 \/ x = p
F(Op(_)) == IF Op(0) THEN []<>Op(2) ELSE FALSE
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(S)
====
