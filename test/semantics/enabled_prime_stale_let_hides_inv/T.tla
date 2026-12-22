---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == LET a == x
        IN /\ a = 0
           /\ x' = 1
           /\ (ENABLED (a = 1 /\ x' = 2))'
Inv == x = 0
====
