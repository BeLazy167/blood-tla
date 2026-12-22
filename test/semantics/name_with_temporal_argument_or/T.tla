---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
One(p, q) == p \/ q
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == One(<>(x = 7), <>(x = 1))
====
