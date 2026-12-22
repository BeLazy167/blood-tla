---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
I(p) == INSTANCE Abs WITH a <- (x + p) % 2
Prop == I(0)!P
====
