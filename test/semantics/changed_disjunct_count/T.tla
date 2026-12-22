---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == (x' = 0 \/ x' = 0) /\ (TRUE \/ TRUE)
====
