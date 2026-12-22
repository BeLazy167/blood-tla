---- MODULE T ----
\* A set without members and a number are an error, as every set and a number are.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}} /\ x = 0
Next ==
  /\ \E k \in 0..8 : Z' = IF Cardinality(Z) < 2 THEN Z \cup {{k}} ELSE {{k}}
  /\ LET A == {s \in Z : FALSE}
         B == {y : y \in A}
     IN x' = IF (\E u \in {B, 1} : TRUE) THEN 1 ELSE 0
====
