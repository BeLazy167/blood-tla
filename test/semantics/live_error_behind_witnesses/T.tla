---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES s, x
vars == <<s, x>>
Init == s = {1, 2, 3} /\ x = 0
Next == (\E i \in s : i < 3) /\ x' = (x + 1) % 5 /\ s' = s
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
P == <>(6 \div (3 - x) = 9)
====
