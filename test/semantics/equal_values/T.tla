---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = <<1, 2>> /\ y = 0
Next == x' = [i \in 1..2 |-> i] /\ y' = y
====
