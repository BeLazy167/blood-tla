---- MODULE T ----
\* Records are ordered by their first field, and by the second one only when the first is the same.
EXTENDS Integers, FiniteSets
VARIABLES f, g, x
Init == f = 3 /\ g = 7 /\ x = 0
Next == x < 3 /\ \E r \in {[n |-> f, m |-> g], [n |-> g, m |-> f], [n |-> f, m |-> f]} : x' = x + 1 /\ f' = (r.n * 97 + 5) % 401 /\ g' = (r.m * 41 + r.n) % 397
Inv == f # 283 \/ g # 294
====
