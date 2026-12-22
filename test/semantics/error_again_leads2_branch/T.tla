---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == \/ x < 3 /\ x' = x + 1
        \/ x = 2 /\ x' = 0
        \/ x = 2 /\ x' = (CASE FALSE -> 1)
Spec == Init /\ [][Next]_x
Prop == (x = 2) ~> []<>(x = 9)
====
