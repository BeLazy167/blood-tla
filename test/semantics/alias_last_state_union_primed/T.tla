---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = UNION {1}
Inv == TRUE
Al == [c |-> x, n |-> x']
====
