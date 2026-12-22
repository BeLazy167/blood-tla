---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == (x = 0 /\ x' \in 1..8) \/ (x > 0 /\ x' = (x + 1) % 9)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(6 \div (1 - x) = 9)
====
