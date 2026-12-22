---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = IF x = 0 THEN 1 ELSE UNION {1}
Inv == TRUE
Al == [c |-> x, n |-> x']
====
