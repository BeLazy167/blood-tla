---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
A == [y |-> x, p |-> PrintT(<<x, 7>>)]
Init == x = 0
Next == x' = x + 1 /\ PrintT(<<x, 1>>)
Inv == x < 2
====
