---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES S, n
Init == S = {} /\ n = 0
Next == n < 71 /\ n' = n + 1 /\ S' = S \cup {70 - n}
Inv == Cardinality(S) = n /\ (n = 0 \/ 71 - n \in S)
====
