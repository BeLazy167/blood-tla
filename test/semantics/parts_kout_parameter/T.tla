---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
D(k) == INSTANCE Abs WITH a <- x, K <- k
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == D(0)!Q /\ [](x \in 0..5)
====
