---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES q, n
S(m) == UNION {[1..i -> {1, 2}] : i \in m..2}
Init == q \in S(1) /\ n = 0
Next == n = 0 /\ n' = 1 /\ q' \in S(2)
Inv == PrintT(<<q, n>>)
====
