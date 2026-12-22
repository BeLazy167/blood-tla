---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q \in UNION {[1..2 -> {1, 2}], [1..2 -> {2, 3, 4}]} /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' = q
Inv == PrintT(<<q, n>>)
====
