---- MODULE T ----
\* All pieces are among the numbers up to 45 until one is not.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 5 /\ x' = (IF Z \subseteq SUBSET (0..45) THEN x + 1 ELSE 5) /\ Z' = {{(q + 1) % 50 : q \in p} : p \in Z}
====
