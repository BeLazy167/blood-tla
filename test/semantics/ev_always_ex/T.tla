---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x \in 0..1
Next == x < 4 /\ x' = x + 2
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == \E i \in 0..6 : <>[](x = i)
====
