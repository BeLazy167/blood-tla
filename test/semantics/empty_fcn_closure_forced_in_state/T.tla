---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, n
Init == n = 0 /\ x = [i \in ({1} \ {1}) |-> i + n]
Next == n < 2 /\ n' = n + 1 /\ x' = [x EXCEPT !["a"] = 1]
\* With an ALIAS the text of the trace is compared: TLC cannot read this function back from <<>>
Shown == [x |-> x, n |-> n]
====
