---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == Assert(x < 1, "x is too large") /\ x' = x + 1
====
