---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == [i \in 1..2, j \in 1..x |-> i + j]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == <<1, 2>> \notin DOMAIN F
====
