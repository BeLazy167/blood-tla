---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, n
Init == x = [i \in {} |-> 1] /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = x
Inv == [x EXCEPT !["a"] = 1] = <<>>
====
