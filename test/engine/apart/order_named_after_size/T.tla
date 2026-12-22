---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
S == UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]}
Init == q = 0 /\ n = Cardinality(S)
Next == n > 1 /\ n' = 1 /\ q' \in S
Inv == PrintT(<<q, n>>)
====
