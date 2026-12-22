---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, n
Init == x = [i \in {} |-> 1] /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ x' = [i \in {} |-> n]
Inv == n < 2
A == [n |-> n, e |-> [x' EXCEPT !["a"] = 1]]
====
