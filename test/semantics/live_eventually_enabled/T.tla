---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Last == x = 3 /\ x' = x
Next == (x < 3 /\ x' = x + 1) \/ Last
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == <>(ENABLED Last)
Q == <>(ENABLED <<Last>>_x)
====
