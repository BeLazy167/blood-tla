---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == \A i \in 0..3 : []<>(x = i)
Q == \A i \in 2..5 : <>(x = i)
====
