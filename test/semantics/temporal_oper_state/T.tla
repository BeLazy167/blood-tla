---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
S(p) == x = p
F(Op(_)) == TRUE ~> Op(2)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == F(S)
====
