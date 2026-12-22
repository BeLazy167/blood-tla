---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES S, T, n
Init == S = {1, 64} /\ T = {} /\ n = 0
Next == \/ n < 6 /\ n' = n + 1 /\ S' = S \cup {n * 13} /\ T' = T \cup {70 - n * 5}
        \/ n > 0 /\ (n + 62) \in S /\ S' = S \ {n + 62} /\ UNCHANGED <<T, n>>
        \/ n > 0 /\ S \subseteq (S \cup T) \ {64} /\ S' = {} /\ UNCHANGED <<T, n>>
Range == 0..70
Inv == /\ (Cardinality(S) = Cardinality(S \cap (0..63)) + Cardinality(S \cap (64..70)))
       /\ (65 \in T <=> T \cap {65} # {})
====
