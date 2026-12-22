---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = x + 1 /\ Assert(x < 1, 5)
Inv == TRUE
A == [y |-> x + 5]
====
