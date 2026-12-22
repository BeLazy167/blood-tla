---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == IsFiniteSet({n \in Nat : n = x}) /\ x' = 1
Inv == TRUE
====
