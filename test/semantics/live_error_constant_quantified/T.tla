---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x = 3 \/ \E i \in {0, 1} : x = 9 /\ 1 \div 0 = i)
====
