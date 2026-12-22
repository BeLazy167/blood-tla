---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = (x + 1) % 5 /\ y' = 1 - y
Spec == Init /\ [][Next]_<<x, y>>
I == ENABLED ((x' = 1 \/ x' = 2) /\ (x' = 2 \/ x > 3) /\ IF y = 0 THEN y' = 1 ELSE y' \in {5, 6}) /\ x < 4
====
