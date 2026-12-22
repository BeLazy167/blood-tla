---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == TRUE
ASSUME PrintT(<<\A y \in {1} : \Ez \in {1} : y = z>>)
====
