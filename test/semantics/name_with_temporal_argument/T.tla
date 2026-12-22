---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Both(p, q) == p /\ q
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == Both(<>(x = 1), [](x < 3))
====
