---- MODULE T ----
EXTENDS Integers, Bags, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 /\ BagToSet(1) = {}
Inv == TRUE
====
