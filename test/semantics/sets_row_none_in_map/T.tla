---- MODULE T ----
\* The map gives a set in one place and a number in the other.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next ==
  /\ x < 4
  /\ LET A == {{(s + x) % 60 : s \in p} : p \in {p \in Z : Cardinality(p) > x}}
     IN x' = x + 1 /\ Z' = IF x = 3 /\ Cardinality({IF i = 1 THEN A ELSE 7 : i \in 1..2}) = 2 THEN {} ELSE A \cup {{x}}
====
