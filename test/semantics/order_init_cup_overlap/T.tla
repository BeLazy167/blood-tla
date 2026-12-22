---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q \in [1..2 -> {1, 3}] \cup [1..2 -> {1, 2}] /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' = q
Inv == PrintT(<<q, n>>)
====
