---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = CASE x = 0 -> 1 [] x = 1 -> 2 [] x = 2 -> 3 [] x = 3 -> 2
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x = 1)
====
