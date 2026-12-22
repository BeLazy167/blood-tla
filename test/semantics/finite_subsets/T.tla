---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

Inv == ({} \in SUBSET Nat) /\ ~(Nat \in SUBSET Int)
====
