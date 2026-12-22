---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x, n
Init == x = [k |-> [i \in {} |-> 1]] /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = [x EXCEPT !.k["a"] = 2]
\* With an ALIAS the text of the trace is compared: TLC cannot read this function back from <<>>
Shown == [x |-> x, n |-> n]
====
