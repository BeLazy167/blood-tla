---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = 0 /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' \in [b : {1, 2}, a : UNION {4..5, 1..1, 5..5}]
Inv == IF n = 0 THEN TRUE ELSE PrintT(<<q, n>>)
====
