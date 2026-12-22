---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
A == x' = (x + 1) % 3 /\ y' = y
B == y < 2 /\ y' = y + 1 /\ x' = x
Next == A \/ B
C == x = 1 /\ y < 2 /\ y' = y + 1 /\ x' = x
Spec == Init /\ [][Next]_vars /\ WF_vars(A) /\ WF_vars(C)
P == <>(y = 2)
====
