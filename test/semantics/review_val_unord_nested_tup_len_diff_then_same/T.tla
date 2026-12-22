---- MODULE T ----
EXTENDS Naturals, Sequences, FiniteSets, TLC, Bags
VARIABLE x
Init == x = (<<1>> \in {<<1>>, <<1, 2>>, <<1, "a">>})
Next == UNCHANGED x
====
