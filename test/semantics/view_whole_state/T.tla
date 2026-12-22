---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
V == <<x, 1>>
Prop == (x = 1) ~> (x = 2)
====
