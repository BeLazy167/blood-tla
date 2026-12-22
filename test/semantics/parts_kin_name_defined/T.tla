---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
No == 1 = 2
D == INSTANCE Abs WITH a <- x, K <- No
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == D!P
====
