---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x \in {}
Next == x' = (x + 1) % 3
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == \A q \in {(CASE x = 5 -> 1)} : x < 9
====
