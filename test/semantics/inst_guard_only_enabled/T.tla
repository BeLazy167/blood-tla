---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
vars == x
A == INSTANCE Abs WITH a <- 0
Next == A!Go /\ x' = (x + 1) % 3
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == []<>(x = 2)
====
