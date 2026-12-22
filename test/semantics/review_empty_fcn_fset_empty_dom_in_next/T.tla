---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = {}
Next == x = {} /\ x' = [{} -> {1}]
====
