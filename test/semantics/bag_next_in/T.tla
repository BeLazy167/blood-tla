---- MODULE T ----
EXTENDS Integers, Bags, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x' = 1 /\ BagIn(1, 5)
Inv == TRUE
====
