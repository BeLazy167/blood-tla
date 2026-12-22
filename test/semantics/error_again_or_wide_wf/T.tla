---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == \/ x < 4 /\ x' \in {x + 1, x + 2}
        \/ x = 2 /\ x' = (CASE FALSE -> 1)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == ((x = 2) ~> []<>(x = 9)) \/ <>[](x = 2)
====
