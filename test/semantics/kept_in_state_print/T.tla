---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC, Bags
VARIABLES x, vt
Init == x \in {0, 1, 2} /\ vt = <<<<x>>>>
Next == UNCHANGED <<x, vt>>
Inv == Print(1, <<x>>)[99] = 1
====
