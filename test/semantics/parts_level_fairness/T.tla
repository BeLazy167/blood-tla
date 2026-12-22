---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
D == INSTANCE Abs WITH a <- 0
Spec == Init /\ [][Next]_x /\ D!P /\ WF_x(Next)
Prop == []<>(x = 1)
====
