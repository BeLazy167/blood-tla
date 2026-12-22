---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == \/ x < 5 /\ x' = x + 1 /\ UNCHANGED <<y, f>>
        \/ x = 4 /\ f = [i \in {"a", "b", "c"} |-> 0] /\ UNCHANGED <<x, y, f>>
====
