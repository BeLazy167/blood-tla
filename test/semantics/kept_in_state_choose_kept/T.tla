---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == LET a == CHOOSE s \in SUBSET {1, 2} : s = {x} IN a = {1} /\ x' = 2 /\ (ENABLED (a = {2} /\ x' = 9))'
Inv == x = 1
====
