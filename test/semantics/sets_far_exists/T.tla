---- MODULE T ----
\* An unused place in the row would be a witness, but only the piece {2} is left at the end.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 11}, {2}, {33, 44}} /\ x = 0
Next == x < 6 /\ x' = (IF \E p \in Z : p # {2} THEN x + 1 ELSE 6) /\ Z' = {{IF x > 1 THEN 2 ELSE (q + x) % 50 : q \in p} : p \in Z}
====
