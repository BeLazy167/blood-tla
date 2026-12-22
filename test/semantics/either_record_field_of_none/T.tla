---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT None
VARIABLES l, n
Init == l = [node |-> 1] /\ n = 0
Next == n' = n + l.node /\ l' = IF n = 1 THEN None ELSE l
====
