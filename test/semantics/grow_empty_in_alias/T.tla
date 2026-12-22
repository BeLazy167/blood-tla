---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, n
Init == m = [x \in {} |-> 0] /\ n = 0
Next == n < 3 /\ n' = n + 1 /\ m' = m
Inv == n < 3
A == [n |-> n, m |-> [m EXCEPT !["k"] = 1]]
====
