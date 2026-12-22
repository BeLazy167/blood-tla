---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = 0
Next == LET a == PrintT(x) IN (x' = 1 /\ a) \/ (x' = 2 /\ a)
====
