---- MODULE T ----
\* The first record of the list is in S only at the end.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
R(i) == [n |-> i, s |-> {i}]
Next == x < 5 /\ x' = x + 1 /\ S' = (IF R(0) \in S THEN {} ELSE S \cup {R(4 - x)}) \cup (IF \E r \in S : r = R(4) THEN {R(3)} ELSE {})
====
