---- MODULE T ----
\* Each witness of the \E makes the successor once more, which the count of generated states shows.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next == \/ x < 3 /\ x' = x + 1 /\ S' = S \cup {x}
        \/ x = 3 /\ (\A q \in S : \E r \in S : r <= q) /\ x' = 4 /\ S' = {}
====
