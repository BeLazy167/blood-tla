---- MODULE T ----
EXTENDS Integers
VARIABLES f, n
Init == f = [i \in 1..3 |-> 0] /\ n = 0
Next == n < 5 /\ n' = n + 1 /\ f' = [f EXCEPT ![2] = n]
Inv == \A i \in 1..3, j \in {3, 4} : f[i] # j \/ i # 2 \/ j = 4
====
