---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
A == x' = x /\ y' = y
B == x' = 1 - x /\ y' = y
Next == A \/ B
Spec == Init /\ [][Next]_vars /\ WF_vars(A)
P == <>(x = 1)
====
