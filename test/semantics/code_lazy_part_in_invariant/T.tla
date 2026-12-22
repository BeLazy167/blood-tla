---- MODULE T ----
EXTENDS Integers
VARIABLES f, x
Init == f = [a |-> {0, 1}, b |-> 0] /\ x = 0
Next ==
    \/ (x' = 1 - x /\ f' = [a |-> 0..1, b |-> 1])
    \/ (x' = 1 - x /\ f' = [a |-> {0}, b |-> 0])
Inv == f \in [a : SUBSET (0..1), b : {0}]
====
