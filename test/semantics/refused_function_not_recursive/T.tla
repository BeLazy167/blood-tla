---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
f == [i \in 1..2 |-> IF i = 1 THEN 1 ELSE f[1]]
Init == x = 0
Next == UNCHANGED x
Inv == f[1] = 1
====
