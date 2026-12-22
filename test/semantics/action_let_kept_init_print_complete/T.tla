---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Two(p) == p /\ p
Init == x \in {1, 2} /\ y = 0 /\ LET a == PrintT(<<x>>) IN a /\ a
Next == UNCHANGED <<x, y>>
Inv == TRUE
====
