---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 0
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A == INSTANCE Abs WITH a <- x, b <- x
Prop == A!P
====
