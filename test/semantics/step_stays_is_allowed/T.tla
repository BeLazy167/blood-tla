---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == (x < 2 /\ x' = x + 1 /\ y' = y) \/ UNCHANGED <<x, y>>
Spec == Init /\ [][Next]_<<x, y>>
P == [][x' > x]_<<x, y>>
====
