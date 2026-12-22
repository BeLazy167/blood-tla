---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == LET a == x
        IN /\ x' = 1
           /\ (ENABLED (a = 1 /\ x' = 2))'
           /\ a = 0
Inv == x = 0
====
