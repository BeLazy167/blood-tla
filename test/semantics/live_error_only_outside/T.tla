---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1 \/ x' = 0
Small == x < 3
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == []<>(6 \div (3 - x) = 9)
====
