---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
A == x = 0 /\ x' = 1
B == x = 0 /\ x' = 2
R == x > 0 /\ x' = 0
Next == A \/ B \/ R
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == \A i \in 0..2 : (x = i) ~> (x = 1)
====
