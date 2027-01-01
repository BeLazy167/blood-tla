---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = x + 1 \/ (x = 1 /\ Assert(FALSE, "late") /\ x' = 7))
Inv == x < 2
====
