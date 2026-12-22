---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == \/ x < 5 /\ x' = x + 1 /\ UNCHANGED <<y, f>>
        \/ (TRUE = (x \in {0, 4, 5} \/ f[x] = 0)) /\ y < 2 /\ y' = y + 1 /\ UNCHANGED <<x, f>>
Or == x = 0 \/ x > 3 \/ f[x] < 2
Implies == x \in 1..3 => f[x] < 2
====
