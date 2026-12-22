---- MODULE T ----
\* UNION of the few sets that pass, which have more members together than there are sets.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next == x < 8 /\ x' = x + 1 /\ S' = UNION {s \in {{0, 1, 2, 3, 4, 5}, {6, 7}, {2}, {}} : Cardinality(s) # x /\ x \notin s}
====
