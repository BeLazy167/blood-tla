---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE Fo(_, _)
Fo(n, O(_)) == IF n = 0 THEN 0 ELSE O(n) + Fo(n - 1, O)
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
====
