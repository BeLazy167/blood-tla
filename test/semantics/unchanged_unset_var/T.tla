---- MODULE T ----
EXTENDS Integers
VARIABLE x, y
Init == x = 1 /\ y = 2
Next == x = 1 /\ x' = 2 /\ (~UNCHANGED <<x, y>>) /\ y' = 2
====
