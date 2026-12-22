---- MODULE T ----
\* Z has room for one member at first, and S has six when Z takes it over.
EXTENDS Integers, FiniteSets
VARIABLES S, Z, x
Init == S = {} /\ Z = {5000} /\ x = 0
Next == x < 6 /\ x' = x + 1 /\ S' = S \cup {x * 1000} /\ Z' = IF x = 5 THEN S ELSE Z
====
