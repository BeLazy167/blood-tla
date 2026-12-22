---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x = 0 /\ "a" \notin Nat /\ x' = 1
====
