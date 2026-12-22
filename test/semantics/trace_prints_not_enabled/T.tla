---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1 /\ PrintT(<<x, 1>>) /\ x < 2 /\ PrintT(<<x, 2>>)
Inv == x < 2
====
