---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
CONSTANT m
Init == x = 1
Next == x' = 2 /\ Len(<<{x, "a"}>>) = 1
Inv == TRUE
====
