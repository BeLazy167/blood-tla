---- MODULE T ----
EXTENDS Integers
VARIABLES f, n
Init == f = [i \in 0..1 |-> 0] /\ n = 0
Next == \/ n < 2 /\ n' = n + 1 /\ f' = [f EXCEPT ![n] = 1]
        \/ f \in (0..1) \X (0..1) /\ n' = 0 /\ f' = f
====
