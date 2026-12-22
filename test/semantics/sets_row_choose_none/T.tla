---- MODULE T ----
\* CHOOSE over a set of sets finds a member until the last step.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 4 /\ x' = x + 1 /\ Z' = (Z \ {CHOOSE p \in Z : (IF x = 3 THEN 6 ELSE x) \in p}) \cup {{x + 1, 8}}
====
