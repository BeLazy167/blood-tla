---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
CONSTANT m
VARIABLE x

Init == x = [a |-> 1]
Next == x' = [x EXCEPT !.a = 2, ![m] = 3]
====
