---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == PrintT(<<ToString((1..50) \X (SUBSET (1..7)))>>)
====
