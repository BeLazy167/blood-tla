---- MODULE T ----
\* A range from a higher to a lower number has no members.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Next == x < 4 /\ x' = x + 1 /\ S' = {q \in (x + 3)..(2 * x) : q \notin S}
====
