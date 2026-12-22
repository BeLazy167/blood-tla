---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 1 /\ y = 0
Next == x' = x + 1 /\ y' = [i \in 1..3, j \in 1..2 |-> i * 10 + j][x, 2]
====
