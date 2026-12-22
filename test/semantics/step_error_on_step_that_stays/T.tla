---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == (x < 2 /\ x' = x + 1 /\ y' = y) \/ (x = 2 /\ UNCHANGED <<x, y>>)
Spec == Init /\ [][Next]_<<x, y>>
P == [][6 \div (2 - x) > 0]_x
====
