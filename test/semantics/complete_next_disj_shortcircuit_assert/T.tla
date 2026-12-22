---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 /\ (x = 0 \/ Assert(FALSE, "boom"))
====
