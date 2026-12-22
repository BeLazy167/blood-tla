---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
ASSUME PrintT(<<LET f[n \in 0..3] == IF n = 0 THEN 0 ELSE f[n - 1] + n IN f[3]>>)
====
