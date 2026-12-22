---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = {IF n = 1 THEN 1 ELSE "a" : n \in {1, 2}}
Next == UNCHANGED x
Inv == TRUE
====
