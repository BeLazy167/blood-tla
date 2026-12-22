---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1} /\ PrintT(<<x, 1>>)
Next == x' = x + 1
Inv == x < 2
====
