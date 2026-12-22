---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in 0..5
Next == x' = x
Spec == Init /\ [][Next]_x
I == x < 2 \/ {x}[1] = 2
====
