---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC, Bags
VARIABLES x, vt
Init == x \in {0, 1, 2} /\ vt = <<<<x>>>>
Next == UNCHANGED <<x, vt>>
Inv == Head(<<<<x>>>> \o <<<<1>>>>)[99] = 1
====
