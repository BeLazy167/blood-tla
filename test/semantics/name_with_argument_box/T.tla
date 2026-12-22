---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Ev(p) == []<>p
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == Ev(x = 1)
====
