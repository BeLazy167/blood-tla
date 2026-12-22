---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC, Bags
VARIABLES x, vt
Init == x \in {0, 1, 2} /\ vt = <<<<x>>>>
Next == UNCHANGED <<x, vt>>
Inv == (CHOOSE t \in DOMAIN SetToBag({<<x>>}) : TRUE)[99] = 1
====
