---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == \/ x = 0 /\ x' \in {1, 4}
        \/ x = 1 /\ x' = 2
        \/ x = 2 /\ x' \in {1, 3}
        \/ x = 3 /\ x' = 1
        \/ x = 4 /\ x' = 5
        \/ x = 5 /\ x' \in {4, 6}
        \/ x = 6 /\ x' = 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
P == []<>(x \in {3, 6})
====
