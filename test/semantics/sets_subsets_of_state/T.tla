---- MODULE T ----
\* The subsets of a set of the state, as a bound and as the next value.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next == \/ x < 3 /\ x' = x + 1 /\ S' = S \cup {x}
        \/ x = 3 /\ \E T \in SUBSET S : Cardinality(T) = 2 /\ S' = T /\ x' = 4
        \/ x = 4 /\ S' \in SUBSET S /\ x' = 5
        \/ x = 5 /\ S' \subseteq S /\ x' = 6
====
