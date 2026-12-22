---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == \E i \in 1..3 : PrintT(<<x, i>>) /\ x < 5 /\ x' = x + i
Inv == x < 2
====
