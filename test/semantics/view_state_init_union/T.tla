---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = UNION {1}
Next == x < 2 /\ x' = x + 1 /\ y' = y
V == x
Inv == x < 9
====
