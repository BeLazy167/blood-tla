---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Up == x < 3 /\ x' = x + 1
Next == IF ENABLED Up THEN Up /\ y' = y ELSE x' = 0 /\ y' = (y + 1) % 2
Spec == Init /\ [][Next]_<<x, y>>
====
