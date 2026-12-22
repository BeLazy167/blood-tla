---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = UNION {{1}, {"a"}}
Next == UNCHANGED x
====
