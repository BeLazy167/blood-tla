---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 9 /\ x' = x + 1 /\ PrintT(<<x, 1>>)
Inv == x < 1
====
