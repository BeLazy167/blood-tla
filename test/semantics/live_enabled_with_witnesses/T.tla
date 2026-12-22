---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES s, x
vars == <<s, x>>
Init == s = {1, 2, 3} /\ x = 0
A == (\E i \in s : i > x) /\ x' = x + 1 /\ s' = s
B == x = 3 /\ x' = 0 /\ s' \in SUBSET s
Next == A \/ B
Spec == Init /\ [][Next]_vars /\ WF_vars(A)
P == <>(~ENABLED A)
Q == []<>(ENABLED B)
====
