---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Next == LET bad == CHOOSE v \in {} : TRUE IN IF x = 0 THEN x' = 1 /\ y' = 0 ELSE x' = bad /\ y' = 0
C == x = 0
Init == x = 0 /\ y = 0
====
