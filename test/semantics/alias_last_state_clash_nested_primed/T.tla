---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = <<{1, "a"}>>
Inv == TRUE
Al == [c |-> x, n |-> x']
====
