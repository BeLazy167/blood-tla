---- MODULE T ----
\* UNION of many sets has the first member of each. Only the sets with x pass, and one of them is {x}.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next ==
  /\ x < 4
  /\ x' = IF x > 0 /\ S = {} THEN 4 ELSE x + 1
  /\ S' = UNION {g \in SUBSET (0..3) : Cardinality(g) = 1 /\ x \in g}
====
