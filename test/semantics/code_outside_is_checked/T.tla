---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == x' = x + 1 /\ UNCHANGED <<y, f>>
Step == TRUE \/ x' = 0
Limit == x < 3
Low == x < 3
====
