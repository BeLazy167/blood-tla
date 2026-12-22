---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
F(Op(_)) == Op(Next)
Spec == Init /\ [][Next]_x /\ F(LAMBDA A : SF_x(A))
Prop == TRUE ~> (x = 2)
====
