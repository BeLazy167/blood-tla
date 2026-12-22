---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = (CHOOSE e \in UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]} : TRUE) /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' = UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]}
Inv == PrintT(<<q, n>>)
====
