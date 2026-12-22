---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
F == LET G == [i \in 1..x |-> i] IN G
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == DOMAIN F = {1}
====
