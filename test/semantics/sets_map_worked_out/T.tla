---- MODULE T ----
\* What the map gives depends on x, and only the members that are there give something.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {0} /\ x = 0
Next == x < 4 /\ x' = x + 1 /\ S' = {(q + x) % 5 : q \in S} \cup (IF x = 1 THEN {4} ELSE {})
====
