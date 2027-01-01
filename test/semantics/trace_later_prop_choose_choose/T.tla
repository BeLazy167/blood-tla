---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = 1 \/ ((CHOOSE y \in {} : TRUE) = 0 /\ x' = 2))
P == [][x' = 0 \/ ((CHOOSE y \in {} : TRUE) = 0)]_x
====
