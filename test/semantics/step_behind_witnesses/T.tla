---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES s, x
vars == <<s, x>>
Init == s = {1, 2, 3} /\ x = 0
Next == (\E i \in s : i > x) /\ x' = (x + 1) % 5 /\ s' = s
Spec == Init /\ [][Next]_vars
P == [][x' < 3]_x
====
