---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = (x + 1) % 5 /\ y' = (y + x) % 3
Spec == Init /\ [][Next]_<<x, y>>
I == ENABLED (\E i \in 1..4 : x' = x + i /\ x' > 4 /\ y' = x') <=> x > 0
====
