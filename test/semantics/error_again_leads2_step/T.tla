---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = x + 1
Spec == Init /\ [][Next]_x
Prop == (x = 2) ~> []<>(x = 9)
Q == [][x < 2 \/ (CHOOSE i \in {1} : FALSE) = 1]_x
====
