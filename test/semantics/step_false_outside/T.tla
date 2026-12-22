---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1
Small == x < 3
Spec == Init /\ [][Next]_x
P == [][x' < 3]_x
====
