---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 1 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == x' = x + 1 /\ y' = 1 - y /\ f' = f
Step == x' < 5
Limit == f[x] = 0
====
