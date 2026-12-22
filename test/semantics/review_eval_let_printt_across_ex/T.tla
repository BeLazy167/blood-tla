---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = 0
Next == LET a == PrintT(x) IN x < 2 /\ \E v \in {1, 2} : x' = v /\ a
====
