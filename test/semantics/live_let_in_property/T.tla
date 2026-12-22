---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == LET top == 3 IN <>(x = top)
Q == LET Far(d) == x = d + 5 IN <>Far(1)
====
