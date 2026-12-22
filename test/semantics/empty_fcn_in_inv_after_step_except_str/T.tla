---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, n
Init == x = <<1>> /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = [i \in {} |-> 1]
Inv == n = 0 \/ [x EXCEPT !["a"] = 1] = <<>>
====
