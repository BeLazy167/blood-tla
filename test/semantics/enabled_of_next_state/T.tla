---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Up == x < 3 /\ x' = x + 1
Next == x' = (x + 1) % 5
P == [][(ENABLED Up)' => x < 2]_x
Spec == Init /\ [][Next]_x
====
