---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == LET y == x IN FALSE
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F
====
