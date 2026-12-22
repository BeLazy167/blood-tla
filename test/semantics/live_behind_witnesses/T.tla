---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES s, x
vars == <<s, x>>
Init == s = {1, 2, 3} /\ x = 0
Next == ((\E i \in s : i > x) /\ x' = x + 1 /\ s' = s) \/ (x = 3 /\ (\E i \in s : i # x) /\ x' = 0 /\ s' = s \ {3}) \/ (x = 2 /\ 3 \notin s /\ x' = 0 /\ s' = s)
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
P == []<>(x = 2)
Q == []<>(x = 3)
====
