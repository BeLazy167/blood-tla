---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x < 3 /\ x' = x + 1 /\ (TRUE \/ TRUE) /\ y' = y /\ (TRUE \/ TRUE)
Inv == x < 2
====
