---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == IsFiniteSet((Int \cup {0}) \cap {1,2})
====
