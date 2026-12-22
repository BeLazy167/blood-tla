---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = (CHOOSE i \in {1} : FALSE)
Spec == Init /\ [][Next]_x
Prop == []((x = 0) => [](x = 0))
====
