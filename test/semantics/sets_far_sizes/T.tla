---- MODULE T ----
\* Which sizes the pieces have, as a set with a bit for each number.
EXTENDS Integers, FiniteSets
VARIABLES Z, x, S
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0 /\ S = {1}
Next == x < 4 /\ x' = x + 1 /\ Z' = {{(q * 2) % 50 : q \in p} \cup (IF x = 2 THEN {(q + 3) % 50 : q \in p} ELSE {}) : p \in Z} /\ S' = {Cardinality(p) : p \in Z}
====
