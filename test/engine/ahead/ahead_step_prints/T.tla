---- MODULE T ----
\* The filter is listed for the first time inside a step.
EXTENDS TLC
VARIABLE x
S == {s \in SUBSET {1} : PrintT(s)}
Init == x = {}
Next == x' \in S
====
