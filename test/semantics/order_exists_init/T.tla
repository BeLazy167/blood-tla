---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == (\E e \in UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]} : q = e) /\ n = 0
Next == n = 0 /\ n' = 1 /\ \E e \in UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]} : q' = e
Inv == PrintT(<<q, n>>)
====
