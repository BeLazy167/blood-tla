---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
M == INSTANCE Sub WITH k <- 1
Next == x' = M!Two /\ y' = 0
Init == x = 0 /\ y = 0
====
