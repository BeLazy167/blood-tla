---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x \in {}
Next == x' = (x + 1) % 3
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == \A q \in {(IF PrintT("seen") THEN (CASE 1 = 2 -> 1) ELSE 2)} : [](x < 9)
====
