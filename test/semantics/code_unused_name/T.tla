---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == \/ x < 5 /\ x' = x + 1 /\ UNCHANGED <<y, f>>
        \/ LET bad == f[x] IN y < 2 /\ y' = y + 1 /\ UNCHANGED <<x, f>>
====
