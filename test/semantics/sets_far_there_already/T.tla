---- MODULE T ----
\* A new piece goes among five others, or is one of them.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z \in {{{0}, {1}, {2}, {3}, {4}}, {{0}, {1}, {2}, {3}, {4}, {5}, {6}}} /\ x = 0
Next == \/ x < 2 /\ x' = x + 1 /\ Z' = {{(r + 1) % 20 : r \in p} : p \in Z}
        \/ x < 4 /\ x' = x + 2 /\ \E q \in 0..1 : Z' \in {(Z \ {{6}}) \cup {{x + q}}, Z}
====
