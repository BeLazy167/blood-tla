---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = SUBSET Nat
Inv == TRUE
Al == [c |-> x, n |-> x']
====
