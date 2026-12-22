---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == \/ x < 3 /\ x' = x + 1 /\ UNCHANGED <<y, f>>
        \/ x > 0 /\ y < 3 /\ y' = y + 1 /\ f' = [f EXCEPT ![x] = y] /\ x' = x
Index == x = 0 \/ f[x] < 2
====
