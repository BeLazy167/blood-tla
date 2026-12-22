---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
S == UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]}
Init == q \in S /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' \in S
Inv == PrintT(<<q, n>>)
====
