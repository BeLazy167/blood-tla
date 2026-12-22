---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
W(A) == WF_x(A)
F(Op(_)) == Op(Next)
Spec == Init /\ [][Next]_x /\ F(W)
Prop == TRUE ~> (x = 2)
====
