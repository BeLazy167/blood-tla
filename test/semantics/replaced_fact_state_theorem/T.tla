---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
ASSUME A1 == TRUE
THEOREM T1 == TRUE
R == TRUE
Pq == TRUE
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
THEOREM T2 == x = 0
====
