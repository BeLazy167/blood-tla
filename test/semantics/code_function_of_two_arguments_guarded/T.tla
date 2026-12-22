---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 1 /\ y = 0
Next == x < 6 /\ x' = x + 1 /\ y' = IF x \in 1..3 THEN [i \in 1..3, j \in 0..2 |-> i * 10 + j][x, y % 3] ELSE 0
====
