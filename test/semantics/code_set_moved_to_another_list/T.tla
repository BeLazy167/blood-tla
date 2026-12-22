---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES S, n
Init == S \in SUBSET {0, 3, 60, 70} /\ n = 0
Next == \/ n = 0 /\ S' = (S \cup {61, 65}) \ {60} /\ n' = 1
        \/ n = 1 /\ S \subseteq (0..65) /\ S' = {70} /\ n' = 2
        \/ n = 1 /\ ~(S \subseteq (0..65)) /\ S' = S \cap (62..70) /\ n' = 3
Inv == n # 2 \/ Cardinality(S) = 1
====
