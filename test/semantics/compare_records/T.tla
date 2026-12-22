---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x = 0 /\ [a |-> 1] # [b |-> "q"] /\ x' = 1
====
