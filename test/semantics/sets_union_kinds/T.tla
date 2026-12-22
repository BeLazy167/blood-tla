---- MODULE T ----
\* UNION of a set of numbers and a set of names is an error only when both are there.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {0} /\ x = 0
Next == x < 3 /\ x' = x + 1 /\ S' = {q \in UNION {IF x = 2 /\ i = 1 THEN {"a"} ELSE {i} : i \in 0..x} : TRUE}
====
