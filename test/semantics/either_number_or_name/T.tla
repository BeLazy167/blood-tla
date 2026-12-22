---- MODULE T ----
EXTENDS Integers
CONSTANT none
VARIABLES x, n
Init == x = 1 /\ n = 0
Next == \/ x' \in {none, 1, 2} /\ n' = n
        \/ n < 3 /\ x' = x /\ n' = IF n = 2 THEN x + 1 ELSE IF x = none THEN n ELSE x
Inv == n < 9
====
