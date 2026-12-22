---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = 0
Next == x' = {1, "a"}
A == [cur |-> x, nxt |-> x']
====
