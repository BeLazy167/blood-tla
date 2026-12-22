---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == LET a == x IN x \in {1, 2, 3} /\ ENABLED (a = x /\ a < 3 /\ x' = 5)
Next == UNCHANGED x
Inv == x < 2
====
