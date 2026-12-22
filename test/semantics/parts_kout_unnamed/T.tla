---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
INSTANCE Abs WITH a <- x, K <- 0
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == Q /\ [](x \in 0..5)
====
