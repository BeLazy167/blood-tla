---- MODULE T ----
EXTENDS Integers
VARIABLE x, y
Init == x = 1 /\ y = 2
Next == y = 2 /\ x' = "a" /\ y' = 3 /\ ~UNCHANGED <<x, y>>
====
