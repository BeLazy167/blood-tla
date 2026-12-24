---- MODULE T ----
CONSTANT m
ASSUME [[a |-> 1] EXCEPT ![m] = 2] = [a |-> 1]
VARIABLE x
Init == x = 0
Next == x' = x
====
