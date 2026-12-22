---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = (x + 1) % 3 /\ y' = y
Spec == Init /\ [][Next]_<<x, y>>
I == ENABLED (x' = 7) /\ ~ENABLED (x' = 7 /\ x < 0)
====
