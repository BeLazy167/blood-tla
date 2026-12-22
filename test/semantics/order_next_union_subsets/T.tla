---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = 0 /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' \in UNION {SUBSET {5, 6}, SUBSET {1, 5}}
Inv == IF n = 0 THEN TRUE ELSE PrintT(<<q, n>>)
====
