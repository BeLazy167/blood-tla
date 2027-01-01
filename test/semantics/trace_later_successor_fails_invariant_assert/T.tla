---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = x + 1 \/ (x = 1 /\ Assert(FALSE, "late") /\ x' = 7))
Inv == IF x = 2 THEN Head(<<>>) = 1 ELSE TRUE
====
