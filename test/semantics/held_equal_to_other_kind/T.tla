---- MODULE T ----
EXTENDS Integers, FiniteSets
CONSTANT none
VARIABLES h, n, r
Init == h = none /\ n = 0 /\ r = 0
Next == n < 5 /\ n' = n + 1 /\ h' = (IF n % 2 = 0 THEN {[a |-> n, b |-> n * 300]} ELSE none) /\ r' = IF h = none THEN 1 ELSE IF h = {} THEN 2 ELSE 3
Inv == r < 3 \/ n < 4
====
