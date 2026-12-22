---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in 0..5
Next == x' = IF x \in {2, 5} THEN x - 2 ELSE x + 1
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x = 1)
====
