---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x \in 0..2
Next == \/ x' = x + 1
        \/ x = 2 /\ x' = (CASE FALSE -> 1)
Spec == Init /\ [][Next]_x
Prop == (x = 2) ~> []<>(x = 9)
====
