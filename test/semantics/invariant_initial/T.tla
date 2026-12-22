---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x \in 0..3 /\ y = "s"
Next == UNCHANGED <<x, y>>
Inv == x # 2
====
