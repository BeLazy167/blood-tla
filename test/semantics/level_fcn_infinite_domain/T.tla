---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [n \in {k \in Nat : k < x} |-> n]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == ~(2 \in DOMAIN F)
====
