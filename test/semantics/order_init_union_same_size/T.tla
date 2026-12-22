---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q \in UNION {[1..1 -> {4, 3}], [1..1 -> {1, 3}]} /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' = q
Inv == PrintT(<<q, n>>)
====
