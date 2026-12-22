---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
A == x < 5 /\ x' = x + 1 /\ PrintT(<<x, "A">>)
B == x < 5 /\ x' = x + 2 /\ PrintT(<<x, "B">>)
Init == x = 0
Next == B \/ A
Inv == x < 2
====
