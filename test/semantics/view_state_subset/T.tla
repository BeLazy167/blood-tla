---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 1
Next == x < 2 /\ x' = x + 1 /\ y' = SUBSET Nat
V == x
Inv == TRUE
====
