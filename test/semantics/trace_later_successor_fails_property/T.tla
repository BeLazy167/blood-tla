---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = x + 1 \/ (x = 1 /\ x' = Head(<<>>)))
P == [][x < 1]_x
====
