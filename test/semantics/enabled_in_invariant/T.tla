---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
A == x < 3 /\ x' = x + 1 /\ y' = y
B == x = 3 /\ y < 2 /\ y' = y + 1 /\ x' = 0
Next == A \/ B
Spec == Init /\ [][Next]_<<x, y>>
I == ENABLED A \/ ENABLED B
====
