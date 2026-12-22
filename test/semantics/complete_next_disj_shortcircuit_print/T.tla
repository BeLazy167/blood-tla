---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 /\ (TRUE \/ PrintT("second"))
====
