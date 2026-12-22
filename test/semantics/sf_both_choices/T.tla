---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
A == x = 0 /\ x' = 1
B == x = 0 /\ x' = 2
R == x > 0 /\ x' = 0
Next == A \/ B \/ R
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next) /\ SF_vars(A) /\ SF_vars(B)
Prop == []<>(x = 1) /\ []<>(x = 2)
====
