---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, n
Init == x = {[i \in {} |-> 1], <<>>} /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = x
Inv == \E f \in {[i \in {} |-> 1], <<>>} : f = <<>> /\ [f EXCEPT !["a"] = 2] = <<>>
====
