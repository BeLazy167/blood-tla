---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Bad == x' = {1}[x]
Next == x' = (x + 1) % 4 \/ (x = 2 /\ Bad)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == []<>(x < 2 \/ ENABLED Bad)
====
