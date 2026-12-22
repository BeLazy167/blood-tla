---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT m
Init == x = 1
Next == x' = 2 /\ {1} \subseteq {x, "a"}
Inv == TRUE
====
