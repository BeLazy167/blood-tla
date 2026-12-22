---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 5 /\ PrintT(<<x, 1>>) /\ x' = x + 1 /\ PrintT(<<x, 2>>)
Inv == x < 2
====
