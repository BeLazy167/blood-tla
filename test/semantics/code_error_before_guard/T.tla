---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == \/ x < 5 /\ x' = x + 1 /\ UNCHANGED <<y, f>>
        \/ y = 0 /\ x > 0 /\ f[x] = 0 /\ y = 1 /\ x' = 1 /\ UNCHANGED <<y, f>>
====
