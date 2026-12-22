---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = 0
Next == x < 2 /\ x' = x + 1
V == IF x = 0 THEN [{} -> {1}] ELSE {<<>>}
====
