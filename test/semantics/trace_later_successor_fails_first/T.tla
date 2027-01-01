---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == TRUE /\ ((x = 1 /\ x' = Head(<<>>)) \/ x' = x + 1)
Inv == x < 2
====
