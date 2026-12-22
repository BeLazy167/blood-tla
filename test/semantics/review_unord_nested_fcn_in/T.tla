---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = ([i \in {1} |-> 1] \in {[i \in {1} |-> 1], [i \in {"a"} |-> 1]})
Next == UNCHANGED x
====
