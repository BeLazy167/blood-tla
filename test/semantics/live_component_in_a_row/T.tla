---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == \/ x \in {0, 2, 4} /\ x' = x + 1
        \/ x \in {1, 3, 5} /\ x' = x - 1
        \/ x \in {1, 3} /\ x' = x + 1
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == []<>(x > 3)
====
