---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {1, 2} /\ PrintT(<<x>>)
Next == x' = x + 1
Inv == x # 4
====
