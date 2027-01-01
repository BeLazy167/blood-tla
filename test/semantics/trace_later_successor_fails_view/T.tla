---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == TRUE /\ ((x' = x + 1 /\ y' \in 1..2) \/ (x = 1 /\ x' = Head(<<>>) /\ y' = 0))
Inv == x < 2
V == x
C == y < 3
====
