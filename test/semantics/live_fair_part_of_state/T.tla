---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
A == x' = (x + 1) % 3 /\ y' = y
B == y < 2 /\ y' = y + 1 /\ x' = x
Next == A \/ B
Spec == Init /\ [][Next]_vars /\ WF_y(Next)
P == <>(y = 2)
====
