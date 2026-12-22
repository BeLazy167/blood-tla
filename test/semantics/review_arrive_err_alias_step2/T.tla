---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = 0
Next == (x = 0 /\ x' = 1) \/ (x = 1 /\ x' = Nat)
A == [cur |-> x, nxt |-> x']
====
