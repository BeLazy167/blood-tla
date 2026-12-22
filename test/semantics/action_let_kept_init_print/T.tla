---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Two(p) == p /\ p
Init == LET a == PrintT(<<7>>) IN x \in {1, 2} /\ a /\ y = 0 /\ a
Next == UNCHANGED <<x, y>>
Inv == TRUE
====
