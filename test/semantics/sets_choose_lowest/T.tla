---- MODULE T ----
\* CHOOSE takes the first member in TLC's order: fewer members first, then the lowest that differs.
EXTENDS Integers, FiniteSets
VARIABLES S, x
Init == S = {} /\ x = 0
Sets == {{3}, {0, 1}, {0, 2}, {1, 2}, {0, 1, 2}, {}}
Next == x < 6 /\ x' = x + 1 /\ S' = LET T == {t \in Sets : t \notin S} IN S \cup {CHOOSE t \in T : TRUE}
Inv == {0, 1, 2} \notin S
====
