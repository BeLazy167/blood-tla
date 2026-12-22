---- MODULE T ----
\* The row has room for five pieces, and a sixth starts the search again.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0}, {11}, {22}, {33}, {44}} /\ x = 0
Next == x < 4 /\ x' = x + 1 /\ \E q \in 0..1 : Z' \in {Z \cup {{(x * 11 + q) % 50}}, Z}
====
