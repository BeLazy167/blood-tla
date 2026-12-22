---- MODULE T ----
\* Equal pieces of two sets count once in Cardinality.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 4 /\ x' = Cardinality({{(q + x) % 50 : q \in p} : p \in Z} \cup {{(x + 2) % 50}, {48}}) /\ Z' = {{(q + 1) % 50 : q \in p} : p \in Z}
====
