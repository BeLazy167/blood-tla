---- MODULE T ----
EXTENDS Integers
VARIABLES c, x
Init == c = "a" /\ x = 0
Next ==
    \/ (x' = 1 - x /\ c' = c)
    \/ (x = 1 /\ (c \in {1, 2}) /\ x' = x /\ c' = c)
====
