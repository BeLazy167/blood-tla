---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A(v) == INSTANCE Abs WITH a <- v
Prop == A(x % 2)!Spec
====
