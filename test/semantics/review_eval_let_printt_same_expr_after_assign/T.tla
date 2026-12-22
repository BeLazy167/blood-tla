---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = 0
Next == LET a == PrintT(x) IN x < 2 /\ x' = x + 1 /\ a /\ a
====
