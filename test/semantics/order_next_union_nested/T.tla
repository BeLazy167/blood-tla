---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = 0 /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' \in UNION {UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]}, {<<9>>, <<0, 0>>}}
Inv == IF n = 0 THEN TRUE ELSE PrintT(<<q, n>>)
====
