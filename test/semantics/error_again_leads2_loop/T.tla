---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3 \/ (x = 2 /\ x' = (CHOOSE i \in {1} : FALSE))
Spec == Init /\ [][Next]_x
Prop == (x = 2) ~> []<>(x = 9)
====
