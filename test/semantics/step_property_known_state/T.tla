---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x \in 0..3 /\ y = 0
Next == x' = (x + 1) % 4 /\ y' = y
P == [][x' > x]_x
====
