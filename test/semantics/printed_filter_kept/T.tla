---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Base == {f \in [1..2 -> 1..3] : f[1] < f[2]}
S == {f \in Base : f[2] = 3}
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<S, S>>)
====
