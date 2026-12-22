---- MODULE T ----
\* The same inside a union that is the domain of functions.
EXTENDS TLC
VARIABLE x
A == {s \in SUBSET {1} : PrintT(s)} \cup {{}}
Init == x \in [A -> {1}]
Next == x' = x
====
