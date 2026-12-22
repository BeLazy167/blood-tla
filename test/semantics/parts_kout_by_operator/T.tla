---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
D == INSTANCE Abs WITH a <- x, K <- 0
W(p) == D!Q /\ p
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == W([](x = 0))
====
