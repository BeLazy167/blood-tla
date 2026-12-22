---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 /\ [{0} -> 1]..2 = {}
Inv == TRUE
====
