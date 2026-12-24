---- MODULE T ----
EXTENDS Integers
CONSTANT m
VARIABLE x
H == [a \in 1..2, b \in 1..2 |-> a + b]
Init == x = [[i \in {1, 2} |-> i] EXCEPT ![m] = 9]
Next == x' = x
====
