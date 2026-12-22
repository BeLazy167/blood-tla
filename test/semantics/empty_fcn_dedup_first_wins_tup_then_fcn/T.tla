---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, n
Init == x = <<>> /\ n = 0
Next == (n = 0 /\ n' = 1 /\ x' = [i \in {} |-> 1]) \/ (n = 1 /\ n' = 2 /\ x' = [x EXCEPT !["a"] = 1])
\* With an ALIAS the text of the trace is compared: TLC cannot read this function back from <<>>
Shown == [x |-> x, n |-> n]
====
