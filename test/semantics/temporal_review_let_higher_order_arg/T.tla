---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
IsOne(v) == v = 1
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET Apply(Op(_)) == <>(Op(x)) IN Apply(IsOne)
====
