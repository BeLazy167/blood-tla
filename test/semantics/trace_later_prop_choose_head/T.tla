---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = 1 \/ (Head(<<>>) = 1 /\ x' = 2))
P == [][x' = 0 \/ ((CHOOSE y \in {} : TRUE) = 0)]_x
====
