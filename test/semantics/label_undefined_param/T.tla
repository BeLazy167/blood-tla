---- MODULE T ----
VARIABLE x
Init == x = 0 /\ L(undef) :: TRUE
Next == UNCHANGED x
====
