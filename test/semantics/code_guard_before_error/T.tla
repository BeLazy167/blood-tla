---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == \/ x > 0 /\ f[x] = 0 /\ x' = x /\ y' = y /\ f' = [f EXCEPT ![x] = 1]
        \/ x < 3 /\ x' = x + 1 /\ UNCHANGED <<y, f>>
        \/ x > 0 /\ 6 \div x = 2 /\ x' = 1 /\ UNCHANGED <<y, f>>
====
