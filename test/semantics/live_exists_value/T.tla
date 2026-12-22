---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == \E i \in {3, 9} : <>(x = i)
Q == \E i \in {8, 9} : <>(x = i)
====
