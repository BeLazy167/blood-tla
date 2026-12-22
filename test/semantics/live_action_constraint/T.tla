---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4 \/ x' = (x + 2) % 4
Odd == x' # 2
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(x = 2)
====
