---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0
Next == LET a == x
            f == [s \in SUBSET {1} |-> a]
        IN /\ a = 0
           /\ x' = 1
           /\ (ENABLED (f[{1}] = 1 /\ x' = 2))'
Inv == x = 0
====
