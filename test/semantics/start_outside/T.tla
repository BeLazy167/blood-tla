---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in 0..5
Next == x' = x
Small == x < 3
Spec == Init /\ [][Next]_x
P == x < 4
====
