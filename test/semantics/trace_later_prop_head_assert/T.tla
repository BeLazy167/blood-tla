---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = 1 \/ (Assert(FALSE, "no") /\ x' = 2))
P == [][x' = 0 \/ (Head(<<>>) = 1)]_x
====
