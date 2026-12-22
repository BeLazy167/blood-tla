---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
f == [i \in 1..2 |-> i]
Init == x = 0 /\ y = 0
Next == x' = f[99] /\ y' = y
====
