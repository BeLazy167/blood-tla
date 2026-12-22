---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == \/ x < 5 /\ x' = x + 1 /\ y' = y /\ f' = [f EXCEPT ![(x % 3) + 1] = x]
        \/ x = 4 /\ f = [i \in 1..4 |-> 0] /\ UNCHANGED <<x, y, f>>
        \/ x = 4 /\ f = [i \in 1..3 |-> 4 - i] /\ UNCHANGED <<x, y, f>>
        \/ x = 5 /\ f = <<3, 4, 2>> /\ x' = 6 /\ y' = 1 /\ f' = f
====
