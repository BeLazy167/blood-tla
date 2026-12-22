---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 - x \/ (x = 0 /\ x' = 1) \/ x' = x
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == []<>(PrintT("s") /\ x = 1)
====
