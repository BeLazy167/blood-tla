---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, n
Init == x = SUBSET [{} -> {1}] /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = x
Inv == PrintT(<<SUBSET [{} -> {1}]>>) /\ PrintT(<<x>>)
====
