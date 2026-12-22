---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == \/ x = 0 /\ x' \in {1, 2}
        \/ x = 1 /\ x' = 2
        \/ x = 2 /\ x' \in {0, 1, 3}
        \/ x = 3 /\ x' \in {2, 1}
        \/ x = 3 /\ x' = (CASE FALSE -> 1)
Spec == Init /\ [][Next]_x
Prop == (x = 3) ~> []<>(x = 9)
====
