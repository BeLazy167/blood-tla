---- MODULE T ----
\* The first fields are equal, and the second ones cannot be compared.
EXTENDS Integers, FiniteSets
VARIABLES f, g, x
Init == f = 3 /\ g = 7 /\ x = 0
Next == x < 4 /\ x' = (IF \E r \in {[n |-> f, t |-> g], [n |-> (IF x = 3 THEN f ELSE g), t |-> "a"]} : r.n = 999 THEN 9 ELSE x + 1) /\ f' = (f * 97 + 5) % 401 /\ g' = (g * 41 + 9) % 397
====
