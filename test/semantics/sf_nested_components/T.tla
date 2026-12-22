---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
G(a, b) == x = a /\ x' = b
Next == G(0,1) \/ G(1,2) \/ G(2,1) \/ G(2,0) \/ G(1,3) \/ G(3,1) \/ G(0,4) \/ G(4,0)
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next) /\ SF_vars(G(1,3)) /\ SF_vars(G(0,4))
Prop == []<>(x = 3)
====
