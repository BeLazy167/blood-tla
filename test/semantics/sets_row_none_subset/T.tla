---- MODULE T ----
\* The empty set is a subset of anything, also of a number.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next ==
  /\ x < 4
  /\ LET A == {{(s + x) % 60 : s \in p} : p \in {p \in Z : Cardinality(p) > x}}
     IN x' = x + 1 /\ Z' = IF x = 3 /\ (A \cap {{70}}) \subseteq 5 THEN {} ELSE A \cup {{x}}
====
