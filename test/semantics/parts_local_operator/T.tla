---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
D(q) == INSTANCE Defs WITH a <- (x + q) % 2
Prop == D(0)!P
====
