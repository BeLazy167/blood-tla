---- MODULE T ----
EXTENDS Integers
VARIABLES x, f, y
Init == x \in 1..3 /\ f = [i \in 1..3 |-> 0] /\ y = 0
Next == \/ y < 2 /\ (\E i \in 1..3 : f' = [f EXCEPT ![i] = @ + 1]) /\ y' = y + 1 /\ x' = x
        \/ y = 1 /\ x' = 1 /\ UNCHANGED <<f, y>>
Inv == f[x] < 2
====
