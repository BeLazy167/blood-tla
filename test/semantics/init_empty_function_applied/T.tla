---- MODULE T ----
EXTENDS Integers
VARIABLES f, n
Init == f = [x \in {} |-> 0] /\ n \in {0, 1}
Next == n' = n + f[1] /\ f' = f
====
