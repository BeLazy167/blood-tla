---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
D == INSTANCE Defs WITH a <- x
Prop == D!Q([](x = 0))
====
