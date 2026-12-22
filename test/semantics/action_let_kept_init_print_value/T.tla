---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Two(p) == p /\ p
Init == LET a == IF PrintT(<<7>>) THEN 1 ELSE 2 IN x = a /\ y = a
Next == UNCHANGED <<x, y>>
Inv == TRUE
====
