---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x \in 0..5
Next == x' = x
Spec == Init /\ [][Next]_x
P == 6 \div (3 - x) < 9
====
