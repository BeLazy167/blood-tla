---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == IF x % 2 = 0 THEN <>(x = 1) ELSE <>(x = 9)
====
