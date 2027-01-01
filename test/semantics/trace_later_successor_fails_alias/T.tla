---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = x + 1 \/ (x = 1 /\ x' = Head(<<>>)))
Inv == x < 2
A == [now |-> x, then |-> x']
====
