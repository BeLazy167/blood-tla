---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
RECURSIVE F
F == 1
G(n) == n * 10
Gf == [n \in 0..5 |-> n * 10]
C1 == 1
Init == x = 0
Next == UNCHANGED x
Inv == F = 1
====
