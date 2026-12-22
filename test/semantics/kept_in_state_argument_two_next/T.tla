---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Chk(a, i) == a = 1 /\ (ENABLED (a = i /\ x' = 9))' /\ a = 1
Init == x = 1
Next == \E i \in {2, 3} : x' = i /\ Chk(x, i)
Inv == x = 1
====
