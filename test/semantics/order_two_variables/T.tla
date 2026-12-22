---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q \in UNION {[1..2 -> {1, 2}], [1..1 -> 1..6]} /\ n \in UNION {4..5, 1..1}
Next == FALSE /\ UNCHANGED <<q, n>>
Inv == PrintT(<<q, n>>)
====
