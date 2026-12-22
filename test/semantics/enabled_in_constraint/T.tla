---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Up == x < 3 /\ x' = x + 1
Next == x' = x + 1
C == ENABLED Up
Spec == Init /\ [][Next]_x
====
