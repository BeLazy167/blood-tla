---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in 0..5
Next == x' = (x + 1) % 6
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(6 \div (3 - x) = 9)
====
