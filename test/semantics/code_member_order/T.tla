---- MODULE T ----
EXTENDS Integers
VARIABLES S, l
Init == S = {} /\ l = 0
Next == \/ \E i \in {3, 1, 2} : i \notin S /\ S' = S \cup {i} /\ l' = i
        \/ \E i \in S, j \in {l, 1} : i # j /\ S' = S \ {i} /\ l' = j
====
