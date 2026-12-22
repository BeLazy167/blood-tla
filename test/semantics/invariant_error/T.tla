---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
f == [i \in 0..1 |-> TRUE]
Init == x = 0
Next == x' = x + 1
Inv == f[x]
====
