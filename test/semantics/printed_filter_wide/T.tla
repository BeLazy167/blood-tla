---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<"solutions", {s \in SUBSET (1..5) : Cardinality(s) = 3}, {f \in [1..2 -> 1..5] : f[1] < f[2]}>>)
====
