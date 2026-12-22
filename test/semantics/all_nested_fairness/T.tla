---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
A == x = 0 /\ x' = 1
B == x = 0 /\ x' = 2
R == x > 0 /\ x' = 0
Next == A \/ B \/ R
vars == x
Spec == Init /\ [][Next]_vars /\ \A i \in {1, 2} : \A j \in {i} : WF_vars(x = j /\ x' = 0) /\ WF_vars(x = 0 /\ x' = j)
Prop == []<>(x = 0)
====
