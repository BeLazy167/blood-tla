---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
RECURSIVE S(_)
S(p) == IF x > 0 THEN x = 2 ELSE p = 0 \/ S(p - 1)
F(Op(_)) == []<>Op(2)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(S)
====
