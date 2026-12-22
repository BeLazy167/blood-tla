---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
A == INSTANCE Abs
Prop == A!Spec
====
