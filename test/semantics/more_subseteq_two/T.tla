---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = {}
Next == x' \subseteq {1, 2} /\ 1 \in x'
Inv == x # {1, 2}
====
