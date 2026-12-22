---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
F(p) == p = 0
D == INSTANCE Abs WITH a <- x, K <- F
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == D!P
====
