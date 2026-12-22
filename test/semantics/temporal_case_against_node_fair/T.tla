---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4 \/ x' = 0
D == <>[](x # 3)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == ~(D /\ <>(x = 1 /\ ~D))
====
