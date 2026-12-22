---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
Init == q = {1} /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ q' \in UNION {SUBSET {2, n}, [1..1 -> {n}], {q}}
Inv == PrintT(<<q, n>>)
====
