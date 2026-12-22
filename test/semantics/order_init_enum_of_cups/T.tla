---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q \in UNION {[1..1 -> {2}] \cup [1..1 -> {1}], {<<5>>}} /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' = q
Inv == PrintT(<<q, n>>)
====
