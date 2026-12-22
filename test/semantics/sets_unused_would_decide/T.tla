---- MODULE T ----
\* The condition holds for the empty set, which an unused place in the row looks like.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 5 /\ x' = (IF \E p \in Z : p = {} \/ (CHOOSE q \in p : TRUE) > 70 THEN 9 ELSE x + 1) /\ Z' = {{(q + 7) % 50 : q \in p} : p \in {p \in Z : Cardinality(p) < 2 \/ x < 2}}
====
