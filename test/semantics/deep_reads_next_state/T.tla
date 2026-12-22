---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES next, at
RECURSIVE Last(_)
Last(n) == IF next[n] = 0 THEN n ELSE Last(next[n])
Init == next = [i \in 1..3 |-> 0] /\ at = 1
Next == \E i, j \in 1..3 : i < j /\ next' = [next EXCEPT ![i] = j] /\ at' = Last(1)' 
Inv == at = Last(1)
====
