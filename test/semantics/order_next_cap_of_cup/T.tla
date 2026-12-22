---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = 0 /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' \in ([1..2 -> {1, 2}] \cup [1..1 -> 1..3]) \cap Seq({1, 2})
Inv == IF n = 0 THEN TRUE ELSE PrintT(<<q, n>>)
====
