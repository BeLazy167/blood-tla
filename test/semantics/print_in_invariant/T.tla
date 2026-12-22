---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == y < 2 /\ y' = y + 1 /\ x' = x
Inv == PrintT(x)
====
