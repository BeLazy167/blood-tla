---- MODULE T ----
EXTENDS Integers
VARIABLES S, T
Init == S = {} /\ T = {}
Next == \/ \E i \in 1..3 : S' = S \cup {i} /\ T' = T
        \/ \E i \in {1, 2, 9} : T' = T \cup {i} /\ S' = S
        \/ S = T /\ S # {} /\ S' = {} /\ T' = {}
        \/ S \subseteq T /\ S' = S \ {1} /\ T' = T \ {9}
        \/ T \subseteq S /\ T' = S \cap T /\ S' = S \ T
====
