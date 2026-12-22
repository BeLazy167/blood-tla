---- MODULE T ----
\* UNION of the sets of sets that pass a test.
EXTENDS Integers, FiniteSets
VARIABLES S, T, n, x
Init == S = {1, 1000} /\ T = {3000} /\ n = 0 /\ x = 0
Next ==
  /\ x < 6 /\ x' = x + 1
  /\ S' = {x * 900, x + 5}
  /\ T' = {x * 800}
  /\ n' = Cardinality(UNION {h \in {S, T} : x * 900 - 900 \in h})
====
