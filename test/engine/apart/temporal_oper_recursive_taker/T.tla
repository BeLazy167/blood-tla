---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
S(p) == x = p
RECURSIVE F(_, _)
F(Op(_), n) == IF n = 0 THEN TRUE ELSE []<>Op(n) /\ F(Op, n - 1)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(S, 3)
====
