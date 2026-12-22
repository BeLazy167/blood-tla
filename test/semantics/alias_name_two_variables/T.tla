---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
VARIABLE y
Init == x = 0 /\ y = 0
Next == x' = (x + 1) % 3 /\ y' = 1
Inv == x < 1
====
