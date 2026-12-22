---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
D == INSTANCE Abs WITH a <- x
E == INSTANCE Base WITH a <- x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == D!P /\ E!T1
====
