---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q \in UNION {UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]}, {<<9>>, <<0, 0>>}} /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' = q
Inv == PrintT(<<q, n>>)
====
