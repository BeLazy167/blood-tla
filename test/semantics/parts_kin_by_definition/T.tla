---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Zero == 0
D == INSTANCE Abs WITH a <- x, K <- Zero
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == D!P
====
