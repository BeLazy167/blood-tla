---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
Prop == x = 0 \/ \A i \in 1..(1 \div 0) : <>(x = i)
====
