---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 5
Spec == Init /\ [][Next]_x /\ WF_x(x' \in 0..9 /\ 6 \div (4 - x') > 0)
P == <>(x = 9)
====
