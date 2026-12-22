---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Init == x = 0 /\ L(x) :: x = 0
Next == UNCHANGED x
====
